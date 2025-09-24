
from todo import ToDoService

def test_ramas_de_trim_y_none():
    s = ToDoService()
    t1 = s.add_task("x", None, "media")
    t2 = s.add_task("y", "   ", "media")
    assert t1.description is None
    assert t2.description is None

def test_completar_idempotente():
    s = ToDoService()
    t = s.add_task("x")
    s.complete_task(t.id)
    t2 = s.complete_task(t.id)
    assert t2.completed is True
