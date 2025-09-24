
from concurrent.futures import ThreadPoolExecutor
from todo import ToDoService

def test_concurrencia_agregar_ids_unicos():
    s = ToDoService()
    n = 100
    def add(i):
        return s.add_task(f"t-{i}")
    with ThreadPoolExecutor(max_workers=8) as ex:
        ids = [f.result().id for f in [ex.submit(add, i) for i in range(n)]]
    assert len(ids) == n and len(set(ids)) == n

def test_memoria_con_1000_tareas():
    s = ToDoService()
    for i in range(1000):
        s.add_task(f"t-{i}", priority="baja")
    assert len(s.list_tasks()) == 1000

def test_estado_tras_eliminar():
    s = ToDoService()
    a = s.add_task("a")
    s.delete_task(a.id)
    ids = [t.id for t in s.list_tasks()]
    assert a.id not in ids
