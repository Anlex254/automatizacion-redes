# Práctica 6: Más scripts en Python para la automatización de redes

## 1. Objetivo de la Práctica
Como equipo, desarrollamos, ejecutamos y validamos tres scripts independientes en Python utilizando el módulo `telnetlib` desde el *Network Automation Container (NAC)* en GNS3, con el propósito de automatizar la configuración y verificación de parámetros de red en distintas topologías de routers Cisco IOSv e integrar toda la documentación en nuestro repositorio `automatizacion-redes`.

---

## 2. Descripción de las Tres Topologías

1. **Topología 1 — Comunicación entre dos routers (`topologia_1_routers.py`):**
   * **Componentes que utilizamos:** 2 routers Cisco IOSv (`R1` y `R2`), 1 Ethernet Switch de administración, 1 nube NAT y 1 contenedor *Network Automation (NAC)*.
   * **Arquitectura:** Conectamos el NAC y la nube NAT al switch de administración junto con la interfaz `GigabitEthernet0/0` de `R1` (`192.168.37.10/24`). Enlazamos ambos routers directamente mediante `GigabitEthernet0/1` (`R1`) hacia `GigabitEthernet0/0` (`R2`) formando un enlace punto a punto (`10.0.0.0/30`).

2. **Topología 2 — Red LAN (`topologia_2_lan.py`):**
   * **Componentes que utilizamos:** 1 router Cisco IOSv (`R1`), 2 Ethernet Switches (`Switch1` de administración y `Switch2` de red LAN), 1 host virtual `VPCS` (`PC1`), 1 nube NAT y 1 contenedor *Network Automation (NAC)*.
   * **Arquitectura:** Conectamos la interfaz `GigabitEthernet0/0` de `R1` a nuestra red de administración (`192.168.37.10/24`) y su interfaz `GigabitEthernet0/1` hacia `Switch2`, donde reside `PC1`, operando como puerta de enlace (*gateway*) de la subred `192.168.10.0/24`.

3. **Topología 3 — Interconexión de dos redes (`topologia_3_dos_redes.py`):**
   * **Componentes que utilizamos:** 1 router Cisco IOSv (`R1`), 3 Ethernet Switches (`Switch1` de administración, `Switch2` para LAN 1 y `Switch3` para LAN 2), 2 hosts virtuales `VPCS` (`PC1` y `PC2`), 1 nube NAT y 1 contenedor *Network Automation (NAC)*.
   * **Arquitectura:** Interconectamos mediante `R1` dos segmentos LAN independientes: el Segmento LAN 1 (`192.168.10.0/24`) a través de `GigabitEthernet0/3` hacia `Switch2`/`PC1`, y el Segmento LAN 2 (`192.168.20.0/24`) a través de `GigabitEthernet0/2` hacia `Switch3`/`PC2`.

---

## 3. Explicación de la Función de Cada Script

* **`src/practica_06/topologia_1_routers.py`:**
  Con este script establecemos una sesión Telnet hacia `192.168.37.10` solicitando nuestras credenciales de forma segura mediante `getpass`, ingresamos al modo de configuración global, asignamos el nombre de host `R1-CORE`, configuramos la interfaz `GigabitEthernet0/1` con la dirección IP `10.0.0.1/30`, la habilitamos con `no shutdown` y consultamos el estado de las interfaces mediante `show ip interface brief`.
* **`src/practica_06/topologia_2_lan.py`:**
  Automatizamos el aprovisionamiento del *gateway* de una red de área local. Nos conectamos por Telnet al router, renombramos el dispositivo a `R1-LAN`, asignamos la dirección `192.168.10.1/24` en `GigabitEthernet0/1`, activamos la interfaz y validamos tanto la configuración específica (`show running-config interface GigabitEthernet0/1`) como la tabla de interfaces (`show ip interface brief`).
* **`src/practica_06/topologia_3_dos_redes.py`:**
  Configuramos simultáneamente dos interfaces de red distintas en el router (`GigabitEthernet0/3` con `192.168.10.1/24` y `GigabitEthernet0/2` con `192.168.20.1/24`), renombramos el equipo a `R1-MULTILAN` y verificamos tanto el estado físico y lógico de los puertos como las rutas directamente conectadas en la tabla de enrutamiento (`show ip route`).

---

## 4. Procedimiento de Ejecución

1. **Construcción en GNS3:** Creamos un proyecto independiente en GNS3 para cada topología, conectando el contenedor `NetworkAutomation-1` y la interfaz `GigabitEthernet0/0` del router principal a un switch conectado a la nube `NAT`.
2. **Configuración de red en el NAC:** Dentro de `NetworkAutomation-1` habilitamos DHCP en el archivo `/etc/network/interfaces` (`auto eth0` e `iface eth0 inet dhcp`) y reiniciamos el nodo para obtener direccionamiento dinámico en la subred `192.168.37.0/24`.
3. **Configuración base de Telnet en Cisco IOSv:** En cada router configuramos la IP `192.168.37.10/24` en `GigabitEthernet0/0`, usuario local, contraseña de modo privilegiado (`enable password`) y acceso remoto en las líneas `vty 0 4` con `login local` y `transport input all`.
4. **Ejecución de los scripts:** Desde la terminal del contenedor NAC creamos los archivos dentro de `src/practica_06/` y los ejecutamos mediante `python3 src/practica_06/<nombre_script>.py`, verificando posteriormente los cambios directamente en la consola de cada router.

---

## 5. Evidencias de los Resultados Obtenidos

### Topología 1: Comunicación entre dos routers
* **Diseño de la topología en GNS3:**
  ![Topología 1 GNS3](topologia-1/01_t1_topologia_gns3.png)
* **Asignación DHCP en el NAC y configuración Telnet en R1:**
  ![DHCP NAC T1](topologia-1/02_t1_dhcp_nac.png)
  ![Configuración Telnet R1 T1](topologia-1/03_t1_config_telnet_r1.png)
* **Creación, ejecución del script y verificación en el router:**
  ![Código Script T1](topologia-1/04_t1_script_codigo.png)
  ![Ejecución Script T1](topologia-1/05_t1_ejecucion_salida.png)
  ![Verificación Router T1](topologia-1/06_t1_verificacion_router.png)

### Topología 2: Red LAN
* **Diseño de la topología en GNS3:**
  ![Topología 2 GNS3](topologia-2/01_t2_topologia_gns3.png)
* **Asignación DHCP en el NAC y configuración Telnet en R1:**
  ![DHCP NAC T2](topologia-2/02_t2_dhcp_nac.png)
  ![Configuración Telnet R1 T2](topologia-2/03_t2_config_telnet_r1.png)
* **Creación, ejecución del script y verificación en el router:**
  ![Código Script T2](topologia-2/04_t2_script_codigo.png)
  ![Ejecución Script T2](topologia-2/05_t2_ejecucion_salida.png)
  ![Verificación Router T2](topologia-2/06_t2_verificacion_router.png)

### Topología 3: Interconexión de dos redes
* **Diseño de la topología en GNS3:**
  ![Topología 3 GNS3](topologia-3/01_t3_topologia_gns3.png)
* **Asignación DHCP en el NAC y configuración Telnet en R1:**
  ![DHCP NAC T3](topologia-3/02_t3_dhcp_nac.png)
  ![Configuración Telnet R1 T3](topologia-3/03_t3_config_telnet_r1.png)
* **Creación, ejecución del script y verificación en el router:**
  ![Código Script T3](topologia-3/04_t3_script_codigo.png)
  ![Ejecución Script T3](topologia-3/05_t3_ejecucion_salida.png)
  ![Verificación Router T3](topologia-3/06_t3_verificacion_router.png)

---

## 6. Problemas Presentados y Soluciones Aplicadas

1. **Salto automático en la lectura de credenciales (`input` / `getpass`):**
   * *Problema:* Al ejecutar nuestros scripts desde la consola de GNS3 integrada en Windows Terminal, el envío de saltos de línea (`\r\n`) provocaba que el búfer de entrada conservara caracteres residuales y saltara la solicitud del nombre de usuario o de la contraseña.
   * *Solución:* Incorporamos las librerías `time` y `termios` para aplicar `termios.tcflush(sys.stdin, termios.TCIFLUSH)` antes de cada lectura de credenciales, garantizando una captura limpia por teclado.
2. **Duplicación de directiva `auto eth0` en el contenedor NAC:**
   * *Problema:* Al editar `/etc/network/interfaces`, la existencia previa de una línea `auto eth0` nos generaba el error `interface declared auto twice` al levantar la red.
   * *Solución:* Reescribimos el archivo `/etc/network/interfaces` únicamente con las directivas `auto eth0` e `iface eth0 inet dhcp` y reiniciamos el nodo para obtener la concesión DHCP sin conflictos.
3. **Seguridad de credenciales en el repositorio:**
   * *Problema:* Necesitábamos evitar el almacenamiento de contraseñas en texto plano dentro de los archivos `.py` versionados en GitHub.
   * *Solución:* Utilizamos `getpass.getpass()` tanto para la contraseña de inicio de sesión como para la contraseña de `enable`.

---

## Conclusiones individuales

### Angel Guadalupe Flores Cuellar

Con el desarrollo de esta práctica comprobamos cómo la automatización mediante Python y telnetlib agiliza el aprovisionamiento de redes en distintos escenarios operativos, desde la configuración de un enlace punto a punto entre dos routers (R1-CORE) hasta el despliegue de puertas de enlace LAN (R1-LAN) y la interconexión simultánea de dos subredes independientes (R1-MULTILAN). Al trabajar con estas tres arquitecturas en GNS3 comprendimos que, aunque la lógica base de conexión remota se mantiene constante, cada topología exige adaptar el direccionamiento IP, las interfaces involucradas y los comandos de diagnóstico adecuados según la complejidad de la red.

### Coral Guadalupe García Camacho

Durante la implementación de los scripts enfrentamos retos técnicos clave para establecer las sesiones Telnet, entre ellos la configuración correcta de DHCP en el contenedor Network Automation (NAC), la habilitación de autenticación local en las líneas VTY de los routers Cisco IOSv y el ajuste del búfer de entrada mediante termios.tcflush para evitar saltos al capturar usuario y contraseña. Posteriormente, validamos el éxito de cada operación tanto mediante las salidas impresas por los scripts (show ip interface brief, show running-config y show ip route) como a través de la verificación directa en la consola de cada dispositivo.

### Yatana Alexandra Nieto

• Esta actividad nos demostró las ventajas estratégicas de automatizar tareas de configuración mediante Python frente a la administración manual tradicional, destacando la reducción drástica de tiempos de despliegue, la estandarización de parámetros y la eliminación de errores humanos repetitivos. Asimismo, integrar los tres códigos y sus respectivas evidencias dentro de nuestro repositorio automatizacion-redes en GitHub siguiendo buenas prácticas de seguridad (como el uso de getpass para proteger credenciales) fortaleció la trazabilidad y el trabajo colaborativo del equipo.

### Paola Berenice Vega Montemayor

Finalmente, concluimos que dominar la programación aplicada a redes abre la puerta hacia infraestructuras más escalables, ordenadas y fáciles de mantener. Como proyección para futuras actividades, consideramos fundamental evolucionar estos scripts migrando de Telnet hacia protocolos cifrados como SSH mediante librerías modernas como Netmiko o Paramiko, así como incorporar la lectura dinámica de inventarios desde archivos externos (JSON o YAML) y manejo de excepciones para automatizar múltiples equipos de forma simultánea y segura.