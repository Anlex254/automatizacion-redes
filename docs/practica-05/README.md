# Práctica 05: Primer script en Python para la automatización de redes

**Equipo:** 5  
**Integrantes:**
- Angel Guadalupe Flores Cuellar
- Coral Guadalupe García Camacho
- Yatana Alexandra Nieto
- Paola Berenice Vega Montemayor

---

## 1. Objetivo
Implementar un script en Python utilizando la librería `telnetlib` desde el contenedor *Network Automation Container (NAC)* en GNS3 para conectarse de forma remota a un router Cisco IOSv y automatizar la configuración de interfaces *Loopback* y el protocolo de enrutamiento dinámico OSPF.

## 2. Relación con prácticas anteriores
En las prácticas anteriores (`01` a `04`) se estableció el flujo de trabajo con Git/GitHub, el manejo de entornos en Python y la representación de dispositivos de red mediante estructuras de datos (`src/dispositivos.py`). En esta práctica se da el salto de modelar dispositivos localmente a enviar comandos reales de configuración hacia un equipo de red virtualizado mediante automatización por Telnet.

## 3. Topología y direccionamiento IP
La topología armada en GNS3 consta de un **Network Automation Container (NAC)**, un **Switch Capa 2 (`CiscoIOSvL2`)**, un **Router (`R1` / Cisco IOSv 15.9)** y una nube **NAT** para brindar acceso a red y DHCP.

| Dispositivo | Interfaz | Dirección IP | Máscara | Rol / Descripción |
| :--- | :--- | :--- | :--- | :--- |
| **NAT Cloud** | `nat0` | `192.168.37.1` / DHCP | `255.255.255.0` | Salida a red y servidor DHCP |
| **NetworkAutomation-1 (NAC)** | `eth0` | `192.168.37.134` | `255.255.255.0` | Host controlador desde donde se ejecuta Python |
| **Switch (`CiscoIOSvL2`)** | `Gi0/0 - Gi0/2` | Capa 2 | N/A | Interconexión entre NAC, NAT y R1 |
| **Router `R1`** | `GigabitEthernet0/0` | `192.168.37.10` | `255.255.255.0` | Interfaz de administración y acceso Telnet |
| **Router `R1`** | `Loopback0` | `1.1.1.1` | `255.255.255.255` | Creada automáticamente por el script |
| **Router `R1`** | `Loopback1` | `2.2.2.2` | `255.255.255.255` | Creada automáticamente por el script |

## 4. Versión de Python y explicación del script
* **Entorno de ejecución:** Contenedor Docker *Network Automation Container* en GNS3 con **Python 3.8** (se ejecutó dentro del contenedor porque en entornos locales con Python 3.13 el módulo estándar `telnetlib` fue eliminado de la biblioteca estándar).
* **Funcionamiento de `src/automatizacion_telnet.py`:**
  1. Solicita de forma interactiva el usuario (`input`) y las contraseñas de acceso y modo privilegiado (`getpass`), evitando almacenar credenciales en texto plano dentro del repositorio.
  2. Abre una sesión TCP/Telnet hacia `192.168.37.10` mediante `telnetlib.Telnet(HOST)`.
  3. Espera los *prompts* `Username:` y `Password:` con `read_until()` y envía las credenciales codificadas en ASCII (`write()`).
  4. Ingresa al modo de configuración global (`conf t`), crea las interfaces `Loopback 0` (`1.1.1.1/32`) y `Loopback 1` (`2.2.2.2/32`), habilita `router ospf 1` anunciando las redes en el `area 0`, sale de la sesión e imprime toda la respuesta del router (`read_all()`).

## 5. Tabla de pruebas

| # | Prueba realizada | Comando / Acción | Resultado esperado | Estado |
| :-: | :--- | :--- | :--- | :-: |
| 1 | Asignación DHCP en NAC | `ifconfig eth0` tras habilitar DHCP | Obtención de IP `192.168.37.134` | Exitoso |
| 2 | Conectividad IP hacia R1 | `ping -c 3 192.168.37.10` | 0% de pérdida de paquetes | Exitoso |
| 3 | Acceso remoto manual | `telnet 192.168.37.10` | Autenticación con usuario `victor` | Exitoso |
| 4 | Ejecución del script | `python3 automatizacion_telnet.py` | Creación de Loopbacks y OSPF sin errores | Exitoso |
| 5 | Verificación en R1 | `show ip interface brief` y `show ip protocols` | `Loopback0`, `Loopback1` en `up/up` y `ospf 1` activo | Exitoso |

## 6. Problemas encontrados y soluciones

| Problema observado | Causa | Solución aplicada |
| :--- | :--- | :--- |
| Error `ifup: interface declared auto twice "auto"` al reiniciar el NAC. | Al descomentar la sección DHCP en `/etc/network/interfaces`, quedó duplicada la directiva `auto eth0` de la sección estática. | Se limpió el archivo dejando únicamente `auto eth0` e `iface eth0 inet dhcp` y se reinició el contenedor. |
| El script saltaba la lectura de `Username:` inmediatamente al ejecutarse en Windows Terminal. | La consola de Telnet de GNS3 en Windows Terminal enviaba caracteres residuales (`\r\n` / `\0`) en el búfer de entrada (`stdin`). | Se incorporó `time.sleep(0.2)` y `termios.tcflush(sys.stdin, termios.TCIFLUSH)` antes de cada lectura de credenciales. |

## 7. Evidencias de ejecución
*(Asegúrate de que los nombres de archivo coincidan con los guardados en `docs/practica-05/evidencias/`)*

1. **Topología en GNS3:**  
   ![Topología GNS3](evidencias/01_topologia_gns3.png)
2. **Dirección IP del NAC y conectividad hacia R1:**  
   ![IP NAC y Ping](evidencias/02_ip_nac_ping.png)
3. **Ejecución del script `automatizacion_telnet.py`:**  
   ![Ejecución Script](evidencias/03_ejecucion_script.png)
4. **Verificación de Loopbacks y OSPF en R1:**  
   ![Verificación R1](evidencias/04_verificacion_r1.png)

## 8. Conclusiones individuales

* **Angel Guadalupe Flores Cuellar:** Dar el paso de solo representar dispositivos como diccionarios o listas en Python (como en las prácticas anteriores) a enviar comandos reales mediante telnetlib me permitió comprender cómo el código puede interactuar directamente con el sistema operativo de un router Cisco. Esta transición demuestra que la programación deja de ser solo un modelo teórico para convertirse en una herramienta real que agiliza configuraciones complejas como OSPF sin errores manuales.
* **Coral Guadalupe García Camacho:** En las prácticas previas organizábamos los datos de la red localmente, pero al integrar el Network Automation Container en GNS3 logramos llevar esa información hacia un dispositivo virtualizado en tiempo real. Configurar la red de administración y ejecutar el script por Telnet me ayudó a entender cómo se comunican los entornos de desarrollo con la infraestructura física o virtual para automatizar tareas repetitivas.
* **Yatana Alexandra Nieto:** Pasar de estructurar datos de equipos de red en archivos locales a aplicar cambios verificables en un router Cisco marca una diferencia clave en la administración moderna de redes. Con este ejercicio comprendí que automatizar la creación de interfaces Loopback y protocolos de enrutamiento no solo ahorra tiempo, sino que también exige buenas prácticas de seguridad, como ocultar credenciales con getpass. 
* **Paola Berenice Vega Montemayor:** Esta práctica consolidó la transición entre modelar dispositivos en Python y ejecutar infraestructura como código sobre un router real en GNS3. Al validar con show ip interface brief y show ip protocols que nuestros comandos modificaron la configuración de R1 de forma remota, quedó claro el impacto práctico que tiene la automatización para estandarizar redes completas.