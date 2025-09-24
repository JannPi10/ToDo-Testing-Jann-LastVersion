
import pytest
from todo import ToDoService

def make():
    return ToDoService()

@pytest.mark.parametrize("title,priority", [("A","alta"),("B","media"),("C","baja")])
def test_agregar_valido(title, priority):
    s = make()
    t = s.add_task(title, "d", priority)
    assert t.id == 1 and t.title == title and t.priority == priority and t.completed is False

@pytest.mark.parametrize("bad_title", ["", "   ", "\t", None])
def test_titulo_invalido(bad_title):
    s = make()
    with pytest.raises(ValueError):
        s.add_task(bad_title, "x", "media")  

@pytest.mark.parametrize("bad_priority", ["urgente", "ALTA", "", None])
def test_prioridad_invalida(bad_priority):
    s = make()
    with pytest.raises(ValueError):
        s.add_task("ok", "x", bad_priority)  

def test_listar_todas_y_filtros():
    s = make()
    a = s.add_task("a", priority="alta")
    b = s.add_task("b", priority="media")
    c = s.add_task("c", priority="baja")
    s.complete_task(b.id)
    all_items = s.list_tasks()
    assert [x.id for x in all_items] == [1,2,3]
    assert {x.id for x in s.list_tasks(priority="alta")} == {a.id}
    assert {x.id for x in s.list_tasks(status="completada")} == {b.id}
    assert {x.id for x in s.list_tasks(priority="baja", status="pendiente")} == {c.id}

@pytest.mark.parametrize("bad_state", ["done",""])
def test_estado_invalido(bad_state):
    s = make()
    s.add_task("a")
    with pytest.raises(ValueError):
        s.list_tasks(status=bad_state)

def test_completar_y_id_inexistente():
    s = make()
    a = s.add_task("a")
    out = s.complete_task(a.id)
    assert out.completed is True
    with pytest.raises(KeyError):
        s.complete_task(999)

def test_eliminar_y_validar_id():
    s = make()
    a = s.add_task("a")
    s.delete_task(a.id)
    with pytest.raises(KeyError):
        s.delete_task(a.id)
    with pytest.raises(KeyError):
        s.delete_task(999)

def test_listar_con_lista_vacia():
    s = make()
    assert s.list_tasks() == []
