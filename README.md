# honeygain-pot

Container Docker que tenta abrir o **Lucky Pot** da Honeygain automaticamente, de tempos em tempos.

> **Aviso:** projeto não oficial, sem relação com a Honeygain. Usa endpoints não documentados do dashboard, que podem mudar a qualquer momento. Automatizar o dashboard pode violar os termos de uso do serviço. Use por sua conta e risco.

## Como funciona

A cada `CHECK_EVERY_MIN` minutos (padrão: 180), o script faz login e tenta abrir o pot.

- Se abrir, registra no log e só volta a tentar após 20 horas.
- Se ainda não estiver liberado (`user_is_not_eligible`), tenta de novo na próxima rodada.

O script **não gera tráfego**: o pot só libera depois que você atinge a meta diária de compartilhamento, com o app da Honeygain ligado em algum dispositivo.

## Requisitos

- Docker e Docker Compose

## Uso

```bash
git clone https://github.com/lukairasDCS/honeygain-pot.git
cd honeygain-pot
cp .env.example .env   # Windows: copy .env.example .env
```

Edite o `.env` com seu e-mail e senha da Honeygain, depois:

```bash
docker compose up -d --build
docker compose logs -f
```

## Configuração

| Variável | Descrição | Padrão |
|---|---|---|
| `HG_EMAIL` | E-mail da conta Honeygain | obrigatória |
| `HG_PASSWORD` | Senha da conta | obrigatória |
| `CHECK_EVERY_MIN` | Intervalo entre tentativas (minutos) | `180` (no compose) |
| `TZ` | Fuso horário dos logs | `America/Fortaleza` |

## Limitações

- Contas com 2FA ou captcha no login não funcionam.
- A senha fica em texto no `.env`. **Nunca** faça commit desse arquivo (já está no `.gitignore`).

## Licença

MIT
