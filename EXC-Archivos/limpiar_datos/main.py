from pathlib import Path
import csv

BASE = Path(__file__).resolve().parent

# utf-8-sig para cvs codificado en excel
archivo = "registros_empresa.csv"

raw_data = BASE / archivo

reporte_limpio = BASE / "registros_limpios.csv"

reporte_problematicos = BASE / "registros_revision.csv"

def proceso_importes(importes):
    return {
        "Total":sum(importes),
        "Promedio":sum(importes)/len(importes), 
        "Maximo":max(importes),
        "Minimo":min(importes)
    }
def crear_csv(diccio):
    with open(reporte_limpio,"w",encoding="utf-8-sig",newline="") as archivo:
        campos = [
            "RegistroID",
            "Empleado",
            "Departamento",
            "Importe",
            "Fecha"
        ]
        escritor = csv.DictWriter(
            archivo,
            fieldnames=campos
        )
        
        escritor.writeheader()
        escritor.writerows(diccio)

def proceso(data):
    total_registros = 0
    total_nombre_vacio = 0
    hay_negativos = False
    departamentos = []
    no_float = []
    empledos = []
    empledos_repetidos = []
    problematicos = []
    importes = []
    datos_limpios = []
    # convertir cada fila en un diccionario
    with open(data, mode="r", encoding="utf-8-sig", newline='') as file, open(reporte_problematicos, "w", encoding="utf-8") as file_wtr:
        file_reader = csv.DictReader(file)

        # Aqui iteramos sobre cada puto fila y dato
        for x in file_reader:
            x["Departamento"] = x["Departamento"].strip().upper()
            x["Empleado"] = x["Empleado"].strip().capitalize()

            try:
                x["Importe"] = float(x["Importe"])
                if x["Importe"] < 0:
                    # agregar problematico negativo
                    problematicos.append((x["RegistroID"],x["Empleado"],x["Departamento"],x["Importe"],x["Fecha"]))
                    hay_negativos = True
                    continue
                else:
                    importes.append(x["Importe"])
            except ValueError:
                no_float.append(x["Importe"])

            if not (x["Empleado"]) in empledos:
                empledos.append(x["Empleado"])
            else:
                empledos_repetidos.append(x["Empleado"])

            departamentos.append(x["Departamento"])
            total_registros += 1

            # valor problematico
            if not x['Empleado'].strip():
                # guardamos toda la informacion del valor invalido
                problematicos.append((x["RegistroID"],x["Empleado"],x["Departamento"],x["Importe"],x["Fecha"]))
                total_nombre_vacio += 1
    
            # si todo sale bien
            datos_limpios.append({
                "RegistroID":x["RegistroID"],
                "Empleado":x["Empleado"],
                "Departamento":x["Departamento"],
                "Importe":x["Importe"],
                "Fecha":x["Fecha"]
            })
        # Guardar
        file_wtr.write("RegistroID,Empleado,Departamento,Importe,Fecha\n")
        for v in problematicos:
            file_wtr.write("\n"+str(v))
    
    print(proceso_importes(importes))
    crear_csv(datos_limpios)


if __name__ == '__main__':
    try:
        # csv
        proceso(raw_data)
    except FileNotFoundError:
        print(f"El archivo {archivo} no existe.")
