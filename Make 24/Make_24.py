# Regeln von Make 24:
# vier Zahlen von 1 bis 9 werden gegeben
# Ziel ist es, diese vier Zahlen mit den 
# Grundrechenarten (+, -, *, /) zu kombinieren,
# um 24 zu erhalten. 
# Jede Zahl muss genau einmal verwendet werden, 
# die Reihenfolge der Zahlen kann beliebig sein.
# Gewinner ist, wer zuerst ein korektes Ergebnis liefert.

# ---------

# Aufgaben:
# 1. 4 Beliebige Ziffern von 1 bis 9 generieren
# 2. Eingabe der vier Zahlen durch den Spieler
# 3. Eingabe der Grundrechenarten durch den Spieler
# 4. Berechnung des Ergebnisses
# 5. Überprüfung, ob das Ergebnis 24 ist
# 6. Ausgabe des Ergebnisses, der Abweichung von 24 und ob der Spieler gewonnen hat oder nicht
# 7. Timer bis das richtige Ergebnis gefunden wurde
# 8. Wiederholung des Spiels, bis der Spieler aufhört

# ---------

# Design:
# 1. (Spieleranzahl eingeben)
# 2. Regeln erklären
# 3. Spiel starten
# 4. Spieler 1 Timer
# 5. Spieler 2 Timer
# 6. Gewinner ermitteln
# 7. Neues Spiel oder Beenden

# ---------
# ---------
# ---------

import random
import time
import re

# Variablen:
player_count = 0
player_number = 0
round_number = 0
player_time = 0
round_time = 0
player_score = []
player_times = {"Runde": round_number, "Zeit": round_time}



# Funktionen:
rule_explanation = "Make 24 ist ein Spiel, bei dem vier Zahlen von 1 bis 9 gegeben werden. Ziel ist es, diese vier Zahlen mit den Grundrechenarten (+, -, *, /) zu kombinieren, um 24 zu erhalten. Jede Zahl muss genau einmal verwendet werden, die Reihenfolge der Zahlen kann beliebig sein. Gewinner ist, wer zuerst ein korrektes Ergebnis liefert.\n Wenn nur eine Person spielt, wird versucht, das eigene Ergebnis zu verbessern."

# multi_game = player_count > 1

# Nummern überprüfen:
def used_exact_numbers(user_input, given_numbers):
    used_numbers = [int(n) for n in re.findall(r'\d+', user_input)]
    return sorted(used_numbers) == sorted(given_numbers)

# Prüfen ob ein Ergebnis möglich ist:
def find_solution(nums, exprs=None):
    if exprs is None:
        exprs = [str(n) for n in nums]
        
    # Basisfall: Nur noch eine Zahl übrig -> prüfen, ob sie 24 ist
    if len(nums) == 1:
        if abs(nums[0] - 24) < 1e-9:
            return exprs[0]
        return None

    # Zwei beliebige Zahlen auswählen und kombinieren
    for i in range(len(nums)):
        for j in range(len(nums)):
            if i == j:
                continue
            
            # Restliche Zahlen und Ausdrücke merken
            next_nums = [nums[k] for k in range(len(nums)) if k != i and k != j]
            next_exprs = [exprs[k] for k in range(len(exprs)) if k != i and k != j]
            
            a, b = nums[i], nums[j]
            ea, eb = exprs[i], exprs[j]
            
            # Alle möglichen Rechenoperationen testen
            candidates = [
                (a + b, f"({ea} + {eb})"),
                (a - b, f"({ea} - {eb})"),
                (a * b, f"({ea} * {eb})")
            ]
            if abs(b) > 1e-9:  # Division durch 0 verhindern
                candidates.append((a / b, f"({ea} / {eb})"))
                
            for val, exp in candidates:
                res = find_solution(next_nums + [val], next_exprs + [exp])
                if res:
                    return res
    return None

def get_solvable_numbers():
    while True:
        numbers = [random.randint(1, 9) for _ in range(4)]
        solution = find_solution(numbers)
        if solution:
            return numbers, solution

# Spielzug:
def play_round():
     numbers, sample_solution = get_solvable_numbers()
     print(f"Die Zahlen sind: {numbers}")
     start_time = time.time()

     while True:
        user_input = input("Bitte gib deine Berechnung ein (z.B. (1+2)*(3+4)): ")
 
        if not used_exact_numbers(user_input, numbers):
            print(f"Bitte verwende genau diese vier Zahlen: {numbers}")
            continue
     
        try:
                result = eval(user_input)
                if abs(result - 24) < 1e-9:
                    end_time = time.time()
                    player_time = end_time - start_time
                    player_times["Runde"] = round_number
                    player_times["Zeit"] = player_time
                    player_score.append(player_times)
                    print(f"Herzlichen Glückwunsch! Du hast 24 erreicht in {player_time:.2f} Sekunden.")
                    if len(player_score) > 1:
                        best_time = min(score["Zeit"] for score in player_score)
                        if player_time < best_time:
                            print(f"Du hast deine bisher beste Zeit verbessert! Deine neue Bestzeit ist {player_time:.2f} Sekunden.")
                        else:
                            print(f"Deine bisher beste Zeit ist {best_time:.2f} Sekunden.")
                else:
                    print(f"Dein Ergebnis ist {result}. Du liegst {abs(result - 24)} von 24 entfernt.")
                    user_input = input("Versuche es erneut oder gebe 'aufgeben' ein, wenn du die Lösungen sehen willst:")
                    if user_input == "aufgeben":
                         print(f"Eine mögliche Lösung wäre gewesen: {sample_solution}")
                         break
        except Exception as e:
            print(f"Ungültige Berechnung: {e}")

# Menü:
print("Willkommen zu Make 24!")
print("Spielen eine oder mehre Personen?")
player_count = int(input("Bitte Anzahl der Spieler eingeben: "))
rule_question =str(input("Sollen die Regeln erklärt werden? (j/n): "))
if rule_question.lower() == "j":
    print(rule_explanation)
start = input("Gib 's' ein, um fortzufahren: ").strip().lower()
if start == "s":
   print("Es geht los!")

# Spiel:

# Solo-Spiel:
if player_count == 1:
    while True:
        round_number += 1
        print(f"\nRunde {round_number}:")
        try:
            play_round()
        except Exception as e:
            print(f"Fehler: {e}")

        play_again = input("Möchtest du noch eine Runde spielen? (j/n): ").strip().lower()
        if play_again != "j":
            print("Danke fürs Spielen! \n Dein Highscore war: {best_time:.2f} Sekunden. Bis zum nächsten mal!")
            break