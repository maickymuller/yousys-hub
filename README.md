# YouSys Hub
Plataforma de monitorização de serviços e gestão de tickets desenvolvida com Python, Flask, Docker e Linux.

## Status

Em desenvolvimento.

## Objetivo

O YouSys Hub tem como objetivo disponibilizar uma plataforma centralizada onde utilizadores possam acompanhar a disponibilidade de serviços essenciais e criar tickets para reporte e acompanhamento de problemas.

O projeto está sendo desenvolvido sobre um servidor Ubuntu próprio e evoluirá gradualmente para uma aplicação completa, com monitorização, persistência de dados, autenticação e acesso externo seguro.

## Tecnologias

- Linux / Ubuntu Server
- Python
- Flask
- HTML / JavaScript
- Docker
- Docker Compose
- Nginx
- Git / GitHub
- SSH
- UFW
- Fail2ban

## Arquitetura atual

```text
Internet / LAN
      │
      ▼
 Ubuntu Server
      │
      ├── Docker
      │    └── YouSys Hub
      │
      ├── Flask API
      │
      ├── Frontend
      │
      ├── UFW
      │
      ├── Fail2ban
      │
      └── SSH
