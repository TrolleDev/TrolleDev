<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/cabecera-dark.svg">
  <img src="assets/cabecera-light.svg" width="100%" alt="TrolleDev, Lucas Trolle Valle. SysAdmin, Cloud y DevOps, Ciberseguridad ofensiva y defensiva. 82 pruebas en CI.">
</picture>

## Hola, soy Lucas

### SysAdmin · Cloud & DevOps · Ciberseguridad

I build the infrastructure, secure it and write the code that runs on top of it. SysAdmin with a Master's in Cloud and DevOps, plus certifications and courses in offensive and defensive cybersecurity. I also write scripts and AI agents that take over repetitive work.

[Infraestructura de servidores Linux y Windows con herramientas optimizadas para empresas](https://github.com/TrolleDev/Linux-Sysadmin-Bash-and-Shell) · [Servidor MCP](https://github.com/TrolleDev/TFG-Servidor-MCP)
<!-- Cuando los tengas, añádelos a la línea de arriba:
 · [LinkedIn](https://www.linkedin.com/in/...) · [Email](mailto:...)
-->

---

### Stack

<p><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stack-dark.svg">
  <img src="assets/stack-light.svg" alt="Linux, Bash, Python, Go, SQL, PostgreSQL, Git, Docker, Kubernetes, Terraform, AWS, GitHub Actions, Nginx y Wazuh">
</picture></p>

También:

- **DevOps:** Git · CI/CD · Terraform · Ansible · Docker Compose · Nginx Proxy Manager · n8n · Zabbix · Uptime Kuma · Tailscale
- **Ciberseguridad:** Nmap · Metasploit · Hydra · Gobuster · WPScan · fail2ban · nftables · pfSense

---

### Proyectos

| Proyecto | Qué es | Stack |
|---|---|---|
| [**Linux Sysadmin**](https://github.com/TrolleDev/Linux-Sysadmin-Bash-and-Shell) | Cuatro laboratorios de infraestructura: dominio Active Directory, DMZ, copias cifradas y RAID 1 con cambio de disco en caliente. 82 pruebas levantan los servicios y los usan. <br><br>[![CI](https://github.com/TrolleDev/Linux-Sysadmin-Bash-and-Shell/actions/workflows/ci.yml/badge.svg)](https://github.com/TrolleDev/Linux-Sysadmin-Bash-and-Shell/actions/workflows/ci.yml) | Bash · Samba · nftables · Duplicity · LVM |
| [**Servidor MCP para Odoo**](https://github.com/TrolleDev/TFG-Servidor-MCP) | Mi TFG. Le pides a Claude o Gemini «crea una tarea para el viernes» y aparece en Odoo. El borrado viene desactivado y el acceso remoto admite token. | Python · MCP · Docker · XML-RPC |
| **Agente de leads** <br>*en diseño* | Recibirá contactos comerciales, los puntuará con IA y hará el seguimiento. | FastAPI · Celery · PostgreSQL · Redis |

---

### Estadísticas de GitHub

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/estadisticas-dark.svg">
  <img src="assets/estadisticas-light.svg" width="100%" alt="Estadísticas de GitHub de TrolleDev: contribuciones, commits, repositorios, estrellas y lenguajes más usados">
</picture>

---

### Ahora mismo

- **Diseñando:** el agente de leads, para desplegarlo en mi homelab.
- **Aprendiendo:** Python a fondo y CI/CD con GitHub Actions. Lo siguiente es llevar Terraform, Kubernetes y Go a un proyecto real.
- **Practicando:** máquinas de TryHackMe y DockerLabs.

---

### Mi homelab en AWS

Un Ubuntu Server en AWS EC2 que administro yo, con cada aplicación en su contenedor. Entro por VPN y ningún panel está abierto a Internet.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/homelab-dark.svg">
  <img src="assets/homelab-light.svg" width="100%" alt="Mi equipo entra por Tailscale a un Ubuntu Server en AWS EC2 con SSH con claves y fail2ban. Docker Compose ejecuta Uptime Kuma, en marcha, y Homarr, en curso. El agente de leads está en diseño. GitHub Actions, Terraform, Prometheus y Grafana están previstos.">
</picture>

#### Aplicaciones

| Aplicación | Para qué sirve | Estado |
|---|---|---|
| **Uptime Kuma** | Comprueba cada minuto que los servicios responden. Lo probé parando SSH a propósito y detectó la caída. | En&nbsp;marcha |
| **Homarr** | Panel de inicio con todos los servicios en una sola página. | En&nbsp;curso |
| **Agente de leads** | FastAPI recibirá los contactos, Redis y Celery los procesarán en segundo plano, Gemini los puntuará, PostgreSQL los guardará y Odoo hará de CRM. | En&nbsp;diseño |
| **Prometheus y Grafana** | Métricas del servidor y de los contenedores. | Previsto |

#### Cómo está desarrollado

- **Contenedores:** cada servicio tiene su carpeta y su `docker-compose.yml`, escrito a mano y validado antes de arrancar. Los datos se guardan fuera del contenedor.
- **Acceso:** los puertos solo escuchan en `127.0.0.1`. Abro los paneles con un túnel SSH que viaja por Tailscale.
- **Seguridad:** SSH con claves, fail2ban y las claves secretas en un `.env` que no se sube a Git. Ningún contenedor recibe el socket de Docker.
- **Lo siguiente:** desplegar con GitHub Actions y levantar el servidor desde cero con Terraform.
