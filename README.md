<h1>Cosas importantes del proyecto</h1>

<h2>.env</h2>
<p>Recuerden crear sus variables de entorno (es decir su archivo .env), igualmente esta el .env.example para que usen como plantilla</p>

<h2>Link de la documentacion</h2>
<p>https://docs.google.com/document/d/1DqNs-AhfhlJixr7lgXD3UAwppFLTchP7NO8u-DrNqQA/edit?usp=sharing</p>

<h2>BD</h2>
<p>Se va a usar docker para la bd, por lo que se añade la imagen del contenedor, recuerden levantarlo para usar la bd, esta va a estar dentro de la carpeta database(los scripts para la bd estan en la carpeta de scripts)</p>
<p>Puerto de la bd:</p>

<h2>Comandos importantes</h2>

<b>poetry install</b>

<p>Ejecutar siempre que se abra por primera vez el o se actualicen las librerias del proyecto</p>

<b>poetry run fastapi dev src/back_end_umisumi/main.py</b>

<p>Para ejecutar el servidor</p>

<b>docker-compose up -d</b>

<p>Para el contenedor de la bd</p>

<h2>IMPORTANTE LEER</h2>
<h2>Recuerden qe cualquier cambio que se realice, se hace una nueva rama que salga de la rama dev (la que esta puesta como predeterminada) y ahi se modifica, NO SE USA LA RAMA DEV NI LA RAMA MAIN PARA AGREGAR COSAS</h2>
