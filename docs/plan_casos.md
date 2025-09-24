
# Plan de Casos de Prueba

## Caja Negra (>=15)
- Altas válidas con prioridades alta, media, baja.
- Título vacío, espacios, tabulación y None.
- Prioridad inválida: "urgente", "ALTA", "" y None.
- Listar todas, filtrar por prioridad, filtrar por estado, combinación de ambos.
- Estado inválido en filtro.
- Completar existente, error al completar inexistente.
- Eliminar existente, error al eliminar inexistente.
- Listar con lista vacía.

## Valores Límite
- Título mínimo 1 carácter no vacío.
- Conjunto finito de prioridades.
- IDs consecutivos comenzando en 1.

## Caja Blanca
- Ramas de trimming y normalización de descripción a None.
- Idempotencia al completar tarea dos veces.
- Validación de estado y prioridad en filtrados.

## Caja Gris
- Concurrencia: 100 altas en paralelo con IDs únicos.
- Memoria: 1000 tareas.
- Estado tras eliminar.
