"""The harness holds every widget a test lets go of until that test's fixtures are torn down.

pytest-qt keeps weak references only, and a window is one reference cycle. Once a test body has
returned, its window is garbage that is still shown. If the collector then runs inside Python code
that Qt is calling for that window (a paintEvent, an eventFilter), the window is deleted under its own
event and the whole run ends with exit 139. See tests/conftest.py, `held_widgets`.
"""

import gc
import sys
import weakref
from types import SimpleNamespace

import pytest
from PyQt6.QtCore import QCoreApplication, QEvent, QObject
from PyQt6.QtWidgets import QWidget

import tests.conftest as harness


class Looped(QWidget):
    """Kept alive by nothing but a reference cycle, as a NotchWindow is once a test lets go of it."""

    def __init__(self):
        super().__init__()
        self.me = self


class Asker(QObject):
    """Says, when Qt delivers the event posted to it, whether a widget outlives a collection."""

    def __init__(self, widget):
        super().__init__()
        self.widget, self.answers = weakref.ref(widget), []

    def customEvent(self, event):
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
    widget = Looped()
    left(widget)
    let_go.append(weakref.ref(widget))
    at_teardown(lambda ref=let_go[-1]: ref() is not None)


def test_it_is_held_before_pytest_qt_processes_the_events_the_body_left(qapp, at_teardown):
    asker = Asker(Looped())
    QCoreApplication.postEvent(asker, QEvent(QEvent.Type.User))  # delivered once the body has returned
    at_teardown(lambda: asker.answers == [True])  # [False]: pytest-qt ran its events before the hook


def test_a_body_that_raises_has_its_widgets_held_too(qapp, request, let_go):
    """A failing test must show its failure, not take the run down at the next paint."""
    call = harness.pytest_runtest_call(request.node)
    next(call)  # the body starts
    let_go.append(weakref.ref(Looped()))
    with pytest.raises(ZeroDivisionError):
        call.throw(ZeroDivisionError())  # the body raises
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


# Last in the file: `let_go` then looks while pytest still has this test's arguments, `make_notch` among them.
def test_make_notch_keeps_the_windows_it_makes_while_the_body_still_runs(make_notch, let_go):
    let_go.append(weakref.ref(make_notch()))  # as `make_notch(...).privacy` does: no name is kept
    gc.collect()
    assert let_go[-1]() is not None
