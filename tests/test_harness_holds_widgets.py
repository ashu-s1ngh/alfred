"""The harness holds every widget a test lets go of until that test's fixtures are torn down.

pytest-qt keeps weak references only, and a window is one reference cycle. Once a test body has
returned, its window is garbage that is still shown. If the collector then runs inside Python code
that Qt is calling for that window (a paintEvent, an eventFilter), the window is deleted under its own
event and the whole run ends with exit 139. See tests/conftest.py, `held_widgets`.

The harness also answers for the cursor: far from every window, until a test places it (`cursor`).
"""

import gc
import sys
import weakref
from types import SimpleNamespace

import pytest
from PyQt6 import sip
from PyQt6.QtCore import QCoreApplication, QEvent, QObject, QPoint
from PyQt6.QtGui import QCursor
from PyQt6.QtWidgets import QWidget

import tests.conftest as harness
from tests.fakes import run_python


class Looped(QWidget):
    """Kept alive by nothing but a reference cycle, as a NotchWindow is once a test lets go of it."""

    def __init__(self):
        super().__init__()
        self.me = self


class Asker(QObject):
    """Says, when Qt delivers the event posted to it, whether a widget outlives a collection.

    It keeps the widget until then: held by nothing, a collection before the harness's hook would take it.
    """

    def __init__(self, widget):
        super().__init__()
        self.kept, self.widget, self.answers = widget, weakref.ref(widget), []

    def customEvent(self, event):
        self.kept = None  # let go of here, and not before: the harness alone holds it now
        gc.collect()  # safe: the event is this object's, not the widget's
        self.answers.append(self.widget() is not None)


@pytest.fixture(scope="module")
def let_go():
    """Weak references to what the tests here dropped: nothing may outlive its own test."""
    dropped = []
    yield dropped
    # pytest-qt ends a widget it was given with deleteLater(), which makes it Qt's until this event.
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
    gc.collect()
    assert [ref for ref in dropped if ref() is not None] == []  # the suite's memory does not grow


@pytest.fixture
def at_teardown():
    """Checks for after the body: pytest-qt has processed its events and closed its widgets by then."""
    checks = []
    yield checks.append
    gc.collect()  # outside any event delivery, so it is safe without the harness too
    assert [check() for check in checks] == [True] * len(checks)


def nothing(widget):
    pass


def shown(widget):
    widget.show()


def closed(widget):
    widget.show()
    widget.close()


@pytest.mark.parametrize("left", [nothing, shown, closed])
def test_a_widget_the_body_lets_go_of_lives_until_the_fixtures_are_torn_down(qapp, at_teardown, let_go, left):
    kept = [Looped()]  # until the check: with no name after the body, a collection before the hook takes it
    left(kept[0])
    let_go.append(weakref.ref(kept[0]))

    def lives_on_the_harness_alone(ref=let_go[-1]):
        kept.clear()  # let go of here, and not before: the harness alone holds it now
        gc.collect()  # outside any event delivery, as the fixture's own
        return ref() is not None

    at_teardown(lives_on_the_harness_alone)


def test_it_is_held_before_pytest_qt_processes_the_events_the_body_left(qapp, at_teardown):
    asker = Asker(Looped())
    QCoreApplication.postEvent(asker, QEvent(QEvent.Type.User))  # delivered once the body has returned
    at_teardown(lambda: asker.answers == [True])  # [False]: pytest-qt ran its events before the hook


def test_a_body_that_raises_has_its_widgets_held_too(qapp, request, let_go):
    """A failing test must show its failure, not take the run down at the next paint."""
    call = harness.pytest_runtest_call(request.node)
    next(call)  # the body starts
    widget = Looped()  # named until the hook has run: with no name, a collection before it would take it
    let_go.append(weakref.ref(widget))
    with pytest.raises(ZeroDivisionError):
        call.throw(ZeroDivisionError())  # the body raises
    del widget  # let go of, as the end of a body does: the harness alone holds it now
    gc.collect()
    assert let_go[-1]() is not None


@pytest.mark.parametrize("without", ["the list", "Qt"])
def test_an_item_without_the_list_and_a_run_that_never_loaded_qt_are_left_alone(qapp, request, monkeypatch,
                                                                               without):
    item = SimpleNamespace(stash=pytest.Stash()) if without == "the list" else request.node
    with monkeypatch.context() as patch:  # undone at once: nothing may import Qt a second time
        if without == "Qt":
            patch.delitem(sys.modules, "PyQt6.QtWidgets")
        call = harness.pytest_runtest_call(item)
        next(call)
        with pytest.raises(StopIteration):  # the body returned, and the hook had nothing to do
            next(call)


# ---- Closed widgets do not pile up
#
# pytest-qt ends every widget it was given with deleteLater(). With no event loop running Qt keeps that
# delete, and so the whole window, until some later test happens to run one: a session had up to 168
# closed windows in it, 930 MB. The harness now has them deleted when their own test is torn down.

@pytest.fixture(scope="class")
def after_teardown():
    """Checks for after a test's own fixtures are gone, the harness's among them.

    A class's fixture is torn down after those of the last test in it, so a test that asks for this
    has a class of its own.
    """
    checks = []
    yield checks.append
    assert [check() for check in checks] == [True] * len(checks)


def gone(named):
    """A check: Qt has deleted the one widget in `named`, and a collection then frees the Python object too.

    The list is the only name the test keeps, and it keeps it until this check: nothing depends on when
    the collector runs, and nothing that pytest still has of the test (its arguments) leads to the widget.
    """
    def check():
        ref, deleted = weakref.ref(named[0]), sip.isdeleted(named.pop())
        gc.collect()
        return deleted and ref() is None

    return check


class TestAWindowGivenToPytestQt:
    @pytest.mark.parametrize("left", [nothing, closed])  # for pytest-qt to close, or closed by the test
    def test_it_is_deleted_when_its_test_is_torn_down_and_not_before(self, make_notch, at_teardown,
                                                                     after_teardown, left):
        named = [make_notch()]
        left(named[0])
        at_teardown(lambda: not sip.isdeleted(named[0]))  # closed by now, and still there
        after_teardown(gone(named))


class TestAWidgetTheHarnessHolds:
    def test_it_is_held_while_the_deletes_are_delivered_and_gone_after(self, qtbot, at_teardown,
                                                                       after_teardown):
        """Qt runs Python code while it deletes (a `destroyed` slot, an event filter): the crash's moment."""
        named, answers = [Looped()], []
        named[0].show()
        ref = weakref.ref(named[0])

        def held_by_the_harness_alone():
            named.clear()  # what the end of the body does to a local name, done where it can be asserted
            gc.collect()
            return ref() is not None

        def asked(*_):
            gc.collect()  # safe: the object Qt is deleting is another one
            answers.append(ref() is not None)

        def freed():
            gc.collect()
            return ref() is None

        given = QWidget()
        qtbot.addWidget(given)
        given.destroyed.connect(asked)
        at_teardown(lambda: not sip.isdeleted(given))  # the name keeps it until pytest-qt has ended it
        at_teardown(held_by_the_harness_alone)
        after_teardown(lambda: answers == [True])  # []: nothing was deleted; [False]: let go of first
        after_teardown(freed)


@pytest.fixture(scope="class")
def qt_core_not_loaded():
    """`sys.modules` and the `PyQt6` package without PyQt6.QtCore, until the test's own fixtures are gone."""
    # What the harness's per-test fixtures import (`motion_off`, `cursor`) is loaded before QtCore is hidden:
    # they are set up after this fixture, and with this test selected alone nothing has loaded `ui.motion`.
    import PyQt6.QtGui  # noqa: F401
    import ui.motion  # noqa: F401

    with pytest.MonkeyPatch.context() as patch:
        # As `hermetic` hides the optional packages: an import would fail, not load Qt a second time.
        patch.setitem(sys.modules, "PyQt6.QtCore", None)
        # Nor is it a name of its package, in such a run: `from PyQt6 import QtCore` would take it from there.
        patch.delattr(PyQt6, "QtCore")
        yield


class TestARunThatNeverLoadedQt:
    def test_it_has_nothing_to_delete_and_its_teardown_does_not_fail(self, qt_core_not_loaded):
        # The harness's teardown comes after this body: an error there is this test's.
        assert sys.modules["PyQt6.QtCore"] is None
        assert not hasattr(sys.modules["PyQt6"], "QtCore")


def test_a_run_that_loaded_qt_and_made_no_application_is_torn_down_without_failing(tmp_path):
    """A fresh interpreter under this harness: what a run of the tests of `core/` alone is."""
    (tmp_path / "test_no_application.py").write_text(
        "from PyQt6.QtCore import QCoreApplication\n\n\n"
        "def test_no_application():\n"
        "    assert QCoreApplication.instance() is None\n")
    # Wherever the temp folder is, pytest looks no further up for its settings: the harness is all it gets.
    (tmp_path / "pytest.ini").write_text("[pytest]\n")
    code = ("import sys, pytest; sys.exit(pytest.main(['-q', '-p', 'no:cacheprovider', "
            "'-p', 'tests.conftest', '--basetemp', 'tmp', 'test_no_application.py']))")
    result = run_python(code, tmp_path)
    assert result.returncode == 0 and "1 passed" in result.stdout, result.stdout + result.stderr


# ---- The cursor is where a test puts it
#
# The pill asks `QCursor.pos()` when it is entered, when its size changes and when its window moves. Left
# to the machine, the pointer of whoever runs the suite on a real display would light the pill in tests
# that know nothing of the pointer.

class Machine:
    """Stands for the pointer of whoever runs the suite: it rests at `at`, and counts who asks."""

    def __init__(self):
        self.at, self.asked = QPoint(10, 10), 0  # where the offscreen platform has it

    def pos(self, *screen):
        self.asked += 1
        return QPoint(self.at)


@pytest.fixture(scope="class")
def machine():
    """What `QCursor.pos` is when the harness comes to it. A class's fixture is set up before the
    harness's own, which belong to each test: the harness's answer lies over this one."""
    machine = Machine()
    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(QCursor, "pos", staticmethod(machine.pos))
        yield machine


def middle(widget) -> QPoint:
    return widget.mapToGlobal(widget.rect().center())


class TestAPointerThatRestsWhereThePillIs:
    def test_it_lights_no_pill_because_the_harness_answers_for_the_cursor(self, machine, make_notch):
        machine.at = middle(make_notch().view_collapsed)  # where every window of a test has its pill
        pill = make_notch().view_collapsed  # made under the pointer, by the ordinary fixture
        assert middle(pill) == machine.at
        assert not pill.property("hovered") and machine.asked == 0


def test_a_cursor_that_a_test_places_is_where_the_pill_finds_it(make_notch):
    window = make_notch()
    pill, step = window.view_collapsed, QPoint(30, 40)
    assert QCursor.pos() == QPoint(*harness.FAR) and not pill.property("hovered")
    harness.cursor_to(middle(pill) + step)
    assert not pill.property("hovered")  # only the answer changes: nothing is told
    window.move(window.pos() + step)  # under the cursor: the pill asks
    assert QCursor.pos() == middle(pill) and pill.property("hovered") is True
    harness.cursor_to()  # far from every window again
    window.move(window.pos() - step)
    assert not pill.property("hovered")


# Last in the file: `let_go` then looks while pytest still has this test's arguments, `make_notch` among them.
def test_make_notch_keeps_the_windows_it_makes_while_the_body_still_runs(make_notch, let_go):
    let_go.append(weakref.ref(make_notch()))  # as `make_notch(...).privacy` does: no name is kept
    gc.collect()
    assert let_go[-1]() is not None
