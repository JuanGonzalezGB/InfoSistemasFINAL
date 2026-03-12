Cree un entorno virtual y luego:

    pip3 install -r requirements.txt

Este comando usa pip para leer el txt y de ahí instalar los requisitos, para este programa solo es necesario pymongo

Ejecute desde main.py

---------------------------------------------------------------------------------

Para crear un entorno virtual

    python3 -m venv --upgrade-deps venv

Con esto creará el entorno virtual, '-m' ejecuta un módulo, en este caso 'venv'(virtual environment), '--upgrade-deps' actualiza pip y setuptools dentro del entorno, finalmente se pone el nombre que le quiere dar a su entorno virtual, en este caso 'venv'.

Para activar el entorno virtual:

    source venv/bin/activate      # Linux/Mac
    venv\Scripts\activate         # Windows

---------------------------------------------------------------------------------

Debe tener mongodb instalado y andando, permitiendo conexiones localhost en el puerto 27017.

Para esta versión, debe tener configurado mongodb para que admin sea 'admin' y la contraseña sea 'ADMINPASS', esto se puede cambiar directamente en este código en el módulo que encontrará en la carpeta infraestructura.