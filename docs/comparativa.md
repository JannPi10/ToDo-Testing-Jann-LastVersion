
# Comparativa de Técnicas

| Técnica     | Qué valida                               | Ventajas                                   | Limitaciones                         | Bugs detectados |
|------------|-------------------------------------------|--------------------------------------------|--------------------------------------|-----------------|
| Caja Negra | Contratos de entradas y salidas           | Centrada en requisitos del usuario         | No ve complejidad interna            | Prioridad inválida, título vacío |
| Caja Blanca| Ramas y caminos del código                | Alta precisión y cobertura                  | Requiere conocer el código           | Idempotencia, validación de estado |
| Caja Gris  | Integración con conocimiento parcial      | Realista y descubre fallos emergentes       | Orquestación más compleja            | Concurrencia, estado tras eliminar |

**Recomendaciones**: mantener dominio inmutable, servicios puros y repositorio aislado; suites separadas y cobertura >85%.
