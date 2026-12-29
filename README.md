## Projects

<table>
<tr>
<td width="50%" align="center" valign="top">
<a href="https://github.com/TrolleDev/Linux-Sysadmin-Bash-and-Shell"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/portada-linux.jpg"><img src="assets/demo-linux.webp" width="395" alt="Linux Sysadmin: la I de LINUX es un servidor y un pingüino, subido a la L, le cambia un disco en caliente."></picture></a>
<br><br>
Infraestructura de servidores Linux y Windows con herramientas optimizadas para empresas: Active Directory, DMZ, copias cifradas y RAID 1.
<br><br>
<a href="https://github.com/TrolleDev/Linux-Sysadmin-Bash-and-Shell"><img src="assets/boton-github.svg" height="36" alt="Ver Linux Sysadmin en GitHub"></a>
<a href="https://github.com/TrolleDev/Linux-Sysadmin-Bash-and-Shell/blob/main/assets/demo-domain.gif"><img src="assets/boton-demo.svg" height="36" alt="Ver la demo de Linux Sysadmin"></a>
</td>
<td width="50%" align="center" valign="top">
<a href="https://github.com/TrolleDev/TFG-Servidor-MCP"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/portada-mcp.jpg"><img src="assets/demo-mcp.webp" width="395" alt="MCP Server: la C es un cable que une Claude con Odoo, con un robot en medio que hace de traductor."></picture></a>
<br><br>
Le pides a Claude o Gemini «crea una tarea para el viernes» y aparece en Odoo.
<br><br>
<a href="https://github.com/TrolleDev/TFG-Servidor-MCP"><img src="assets/boton-github.svg" height="36" alt="Ver el servidor MCP en GitHub"></a>
<a href="https://github.com/TrolleDev/TFG-Servidor-MCP/blob/main/server.py"><img src="assets/boton-code.svg" height="36" alt="Ver el código del servidor MCP"></a>
</td>
</tr>
<tr>
<td colspan="2" align="center">
<a href="https://github.com/TrolleDev/Agentes-de-IA"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/portada-agentes.jpg"><img src="assets/demo-agentes.webp" width="817" alt="AI Agents: una oficina en corte. Los leads recorren una cinta: Vera los puntúa, Bruno escribe la respuesta, Carmen los apunta en el CRM y Nico los envía como un avión de papel."></picture></a>
<br><br>
Una oficina con cuatro agentes de IA que atiende a los leads de una empresa: puntúan, redactan, archivan y hacen seguimiento. Una persona tiene siempre la última palabra.
<br><br>
<a href="https://github.com/TrolleDev/Agentes-de-IA"><img src="assets/boton-github.svg" height="36" alt="Ver Agentes de IA en GitHub"></a>
<a href="https://github.com/TrolleDev/Agentes-de-IA/blob/main/docs/oficina.png"><img src="assets/boton-panel.svg" height="36" alt="Ver el panel de Agentes de IA"></a>
</td>
</tr>
</table>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/cabecera-dark.svg">
  <img src="assets/cabecera-light.svg" width="100%" alt="TrolleDev, Lucas Trolle Valle. SysAdmin, Cloud &amp; DevOps, offensive &amp; defensive cybersecurity. 82 pruebas en CI.">
</picture>

## Hola, soy Lucas

### SysAdmin · Cloud & DevOps · Cybersecurity

I build the infrastructure, secure it and write the code that runs on top of it. SysAdmin with a Master's in Cloud and DevOps, plus certifications and courses in offensive and defensive cybersecurity. I also write scripts and AI agents that take over repetitive work.

<!-- Cuando los tengas, quita estas dos líneas de comentario:
[LinkedIn](https://www.linkedin.com/in/...) · [Email](mailto:...)
-->

---

### Technologies I use

<p><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stack-dark.svg">
  <img src="assets/stack-light.svg" alt="Linux, Bash, Python, Go, SQL, PostgreSQL, Git, Docker, Kubernetes, Terraform, AWS, GitHub Actions, Nginx y Wazuh">
</picture></p>

Also:

- **DevOps:** Git · CI/CD · Terraform · Ansible · Docker Compose · Nginx Proxy Manager · n8n · Zabbix · Uptime Kuma · Tailscale
- **Cybersecurity:** Nmap · Metasploit · Hydra · Gobuster · WPScan · fail2ban · nftables · pfSense

---

### Estadísticas de GitHub

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/estadisticas-dark.svg">
  <img src="assets/estadisticas-light.svg" width="100%" alt="Estadísticas de GitHub de TrolleDev: contribuciones, commits, repositorios, estrellas y lenguajes más usados">
</picture>

---

### Ahora mismo

- **Aprendiendo:** Python a fondo y CI/CD con GitHub Actions. Lo siguiente es llevar Terraform, Kubernetes y Go a un proyecto real.
- **Practicando:** máquinas de TryHackMe y DockerLabs.

---

### Mi homelab en AWS

Un Ubuntu Server en AWS EC2 que administro yo, con cada aplicación en su contenedor. Entro por VPN y ningún panel está abierto a Internet.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/homelab-dark.svg">
  <img src="assets/homelab-light.svg" width="100%" alt="Mi equipo entra por Tailscale a un Ubuntu Server en AWS EC2 con SSH con claves, fail2ban, parches automáticos y contenedores sin permisos extra. Docker Compose ejecuta Homarr, Uptime Kuma, Beszel, Dozzle y los agentes de IA que atienden los leads.">
</picture>

#### Aplicaciones

| Aplicación | Para qué sirve |
|---|---|
| **Homarr** | Panel de inicio: todos los servicios en una sola página. |
| **Uptime Kuma** | Comprueba cada minuto que los servicios responden. Lo probé parando SSH a propósito y detectó la caída. |
| **Beszel** | CPU, memoria y disco del servidor y de cada contenedor. |
| **Dozzle** | Registros de los contenedores en directo, desde el navegador. |
| **[Agentes&nbsp;de&nbsp;IA](https://github.com/TrolleDev/Agentes-de-IA)** | Cuatro agentes puntúan cada lead de 0 a 100, redactan la respuesta, lo apuntan en el CRM y preparan el seguimiento. Hecho con FastAPI, Redis, Celery, PostgreSQL y Gemini. |

#### Hardening

- **SSH:** solo con claves, sin contraseñas ni acceso de root.
- **fail2ban:** bloquea las IP que insisten en entrar.
- **Red:** los puertos solo escuchan en `127.0.0.1`. Abro los paneles con un túnel SSH que viaja por Tailscale.
- **Parches:** las actualizaciones de seguridad se instalan solas.
- **Contenedores:** `no-new-privileges` y tope de memoria. Ningún panel toca el socket de Docker: pasa por un proxy que solo deja leer.
- **Secretos:** en un `.env` que no se sube a Git.

#### Cómo está desarrollado

- **Docker Compose:** cada servicio tiene su carpeta y su `docker-compose.yml`, escrito a mano y validado antes de arrancar.
- **Datos:** se guardan fuera del contenedor, con una copia de seguridad diaria.
