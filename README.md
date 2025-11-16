
# Desafio Free Fire

## Descrição da solução
Simulação de um battle-royale simples usando uma `deque` para modelar encontros em círculo e um `dict`/`set` para controlar jogadores vivos.
A cada encontro, dois jogadores são selecionados (removidos do início da fila) e competem; o vencedor volta ao final da fila.

### Estruturas usadas
- `deque` para fila/rodízio de jogadores (O(1) popleft/append).
- `dict` para lookup rápido dos jogadores vivos.

### Complexidade
- Cada encontro é O(1) em média (operações de fila/lookup).
- Espaço O(n) para os jogadores.

### Execução
```bash
python3 main.py [num_players]
```
