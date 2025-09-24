
from __future__ import annotations
from .service import ToDoService, ALLOWED_PRIORITIES

def fmt(t):
    return f"[{t.id}] {t.title} | prio={t.priority} | estado={'✓' if t.completed else '…'}"

def print_list(items):
    if not items:
        print("Sin tareas")
        return
    for t in items:
        print(fmt(t))

def main():
    s = ToDoService()
    while True:
        print("\n1) Agregar  2) Listar  3) Filtrar prio  4) Filtrar estado  5) Completar  6) Eliminar  0) Salir")
        op = input("> ").strip()
        if op == "1":
            title = input("Título: ").strip()
            desc = input("Descripción (opcional): ").strip()
            pr = (input("Prioridad [alta|media|baja] (enter=media): ").strip() or "media")
            if pr not in ALLOWED_PRIORITIES or not title:
                print("Entrada inválida"); continue
            s.add_task(title, desc or None, pr)  
            print("OK")
        elif op == "2":
            print_list(s.list_tasks())
        elif op == "3":
            pr = input("Prioridad [alta|media|baja]: ").strip()
            if pr not in ALLOWED_PRIORITIES:
                print("Entrada inválida"); continue
            print_list(s.list_tasks(priority=pr))  
        elif op == "4":
            st = input("Estado [pendiente|completada]: ").strip()
            if st not in ("pendiente","completada"):
                print("Entrada inválida"); continue
            print_list(s.list_tasks(status=st))
        elif op == "5":
            raw = input("ID a completar: ").strip()
            if not raw.isdigit():
                print("ID inválido"); continue
            iid = int(raw)
            ids = {t.id for t in s.list_tasks()}
            if iid not in ids:
                print("ID inexistente"); continue
            s.complete_task(iid); print("OK")
        elif op == "6":
            raw = input("ID a eliminar: ").strip()
            if not raw.isdigit():
                print("ID inválido"); continue
            iid = int(raw)
            ids = {t.id for t in s.list_tasks()}
            if iid not in ids:
                print("ID inexistente"); continue
            s.delete_task(iid); print("OK")
        elif op == "0":
            break
        else:
            print("Opción inválida")
if __name__ == "__main__":
    main()
