import json

class Tape:
    def __init__(self, input_string="", blank_symbol="_"):
        self.tape = dict(enumerate(input_string))
        self.blank = blank_symbol
        self.head = 0

    def read(self):
        return self.tape.get(self.head, self.blank)

    def write(self, symbol):
        self.tape[self.head] = symbol

    def move(self, direction):
        if direction == "R":
            self.head += 1
        elif direction == "L":
            self.head -= 1

    def __str__(self):
        if self.tape:
            min_index = min(self.tape.keys())
            max_index = max(self.tape.keys())
        else:
            min_index = self.head
            max_index = self.head

        min_index = min(min_index, self.head) - 1
        max_index = max(max_index, self.head) + 1

        s = ""
        for i in range(min_index, max_index + 1):
            cell = self.tape.get(i, self.blank)
            s += f"[{cell}]" if i == self.head else cell
        return s

class TuringMachine:
    def __init__(self, states, input_alphabet, tape_alphabet, transitions,
                 start_state, accept_states, reject_states):
        self.states = states
        self.input_alphabet = input_alphabet
        self.tape_alphabet = tape_alphabet
        self.transitions = transitions
        self.start_state = start_state
        self.accept_states = accept_states
        self.reject_states = reject_states
        self.reset()

    def reset(self):
        self.state = self.start_state
        self.tape = None

    def load_tape(self, input_string):
        self.tape = Tape(input_string)

    def step(self):
        symbol = self.tape.read()
        key = (self.state, symbol)

        if key not in self.transitions:
            return False

        new_state, new_symbol, direction = self.transitions[key]
        self.tape.write(new_symbol)
        self.tape.move(direction)
        self.state = new_state
        return True

    def run(self, max_steps=1000, step_by_step=True):
        if self.tape is None:
            print("Error: no hay cinta cargada.")
            return

        steps = 0
        while self.state not in self.accept_states and self.state not in self.reject_states:
            if steps >= max_steps:
                print("Límite de pasos alcanzado.")
                break
            if step_by_step:
                print(f"Paso {steps}: Estado={self.state}, Cinta={self.tape}")
                input("Presiona Enter para continuar.")
            if not self.step():
                break
            steps += 1

        print("\n*** Resultado final ***")
        if self.state in self.accept_states:
            print("Cadena ACEPTADA ✅")
        elif self.state in self.reject_states:
            print("Cadena RECHAZADA ❌")
        else:
            print("Ejecución detenida sin resultado definido.")
        print(f"Estado final: {self.state}")
        print(f"Cinta final: {self.tape}")
        print(f"Pasos ejecutados: {steps}")


def cargar_maquina_desde_json(ruta):
    with open(ruta, "r") as f:
        data = json.load(f)

    transiciones = {}
    for k, v in data["transitions"].items():
        k = k.strip("()")
        estado, simbolo = k.split(", ")
        transiciones[(estado, simbolo)] = tuple(v)

    tm = TuringMachine(
        set(data["states"]),
        set(data["input_alphabet"]),
        set(data["tape_alphabet"]),
        transiciones,
        data["start_state"],
        set(data["accept_states"]),
        set(data["reject_states"])
    )
    return tm


def main():
    print("Cargando máquina de Turing desde 'maquina_0n1n.json'\n")
    try:
        tm = cargar_maquina_desde_json("maquina_0n1n.json")
        print("La Maquina está lista para usarse.\n")
    except Exception as e:
        print(f"Error al cargar la máquina: {e}")
        return

    while True:
        print("\n*** Simulador de Máquina de Turing ***")
        print("Selecciona una de las siguientes opciones(escribe 1 - 2 - 3)")
        print("1) Modo manual")
        print("2) Modo automático")
        print("3) Cerrar")
        opcion = input("Elige una opción: ").strip()

        if opcion == "3":
            print("Cerrando...")
            break

        if opcion not in ("1", "2"):
            print("Opción inválida. Intenta de nuevo.")
            continue

        entrada = input("Ingresa la cadena de entrada (ej: 0011) : ").strip()
        tm.reset()
        tm.load_tape(entrada)

        if opcion == "1":
            tm.run(step_by_step=True)
        else:
            s = input("Límite de pasos (presiona ENTER para 1000): ").strip()
            try:
                max_steps = int(s) if s else 1000
            except ValueError:
                max_steps = 1000
            print("Ejecutando en modo automático...\n")
            tm.run(max_steps=max_steps, step_by_step=False)

        input("\nPresiona Enter para volver al menú.")


if __name__ == "__main__":
    main()
