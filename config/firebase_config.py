# config/firebase_config.py
import firebase_admin
from firebase_admin import credentials, firestore
import os # Se importa 'os' para construir una ruta de archivo más robusta

def initialize_firebase():
    """
    Inicializa la conexión con Firebase usando las credenciales.
    Esta función solo debe llamarse una vez al inicio de la aplicación.
    """
    try:
        # Construye la ruta al archivo de credenciales de forma segura
        # Esto funciona sin importar desde dónde se ejecute el script principal
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        credential_path = os.path.join(base_dir, 'config', 'credentials.json')

        cred = credentials.Certificate(credential_path)
        
        # IMPORTANTE: Reemplaza 'https://<TU-ID-DE-PROYECTO>.firebaseio.com' con la URL real de tu base de datos.
        # Puedes encontrarla en la consola de Firebase -> Firestore Database.
        firebase_admin.initialize_app(cred, {
            'databaseURL': 'https://<TU-ID-DE-PROYECTO>.firebaseio.com'
        })
        
        print("✅ Conexión con Firebase establecida.")
        return firestore.client()
        
    except FileNotFoundError:
        print("❌ ERROR CRÍTICO: No se encontró el archivo 'credentials.json'.")
        print(f"Asegúrate de que el archivo esté en la ruta: {credential_path}")
        exit() # Termina el programa si no se puede conectar
    except Exception as e:
        print(f"❌ ERROR CRÍTICO: No se pudo inicializar Firebase: {e}")
        print("Verifica que la URL de la base de datos en 'firebase_config.py' sea correcta.")
        exit() # Termina el programa si hay otro error de conexión

# Se crea el cliente de la base de datos que será importado por otras partes de la aplicación.
db = initialize_firebase()