
import sys, pathlib
sys.path.append(str(pathlib.Path(__file__).parent/'src'))
from todo import ToDoService

s = ToDoService()
s.add_task("Comprar café", "250g molido", "alta")
s.add_task("Leer paper de testing", priority="media")
s.add_task("Hacer ejercicio", priority="baja")
s.complete_task(2)
print("Todas:")
for t in s.list_tasks():
    print(f"- {t.id} | {t.title} | {t.priority} | {'OK' if t.completed else 'PEND'}")
print("\nPendientes (baja):")
for t in s.list_tasks(priority="baja", status="pendiente"):
    print(f"- {t.id} | {t.title}")
