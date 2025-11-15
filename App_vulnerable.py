import os
import subprocess

#1 - hardcodeo de contraseña (posible filtración de información confidencial)
DB_PASSWORD = "S3cr3tP@ssw0rd!"

def run_shell_command(command):
    # 2 - uso inseguro shell=True (inyección de comandos maliciosos)
    subprocess.Popen(command, shell=True)

def evaluate_user_input(s):
    # 3 - uso de de eval() con datos del usuario (ejecución de código arbitrario)
    return eval(s)

def save_user_file(base_dir, filename, content):
    # 4 - manejo inseguro de rutas: concat directo sin validación
    path = base_dir + "/" + filename
    with open(path, "w") as f:
        f.write(content)

def main():
    try:
        user_cmd = input("comando para ejecutar: ")
        run_shell_command(user_cmd)

        expr = input("expresión para evaluar: ")
        result = evaluate_user_input(expr)
        print("resultado:", result)

        fname = input("nombre de archivo a guardar: ")
        text = input("texto a guardar: ")
        save_user_file("/tmp", fname, text)

        print("Conexión a BD usando contraseña:", DB_PASSWORD)
    except Exception:
        # 5 - captura excesiva de excepciones y silencia todo
        pass

if __name__ == "__main__":
    main()
