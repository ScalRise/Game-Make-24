# Regeln von Make 24:
# vier Zahlen von 1 bis 9 werden gegeben
# Ziel ist es, diese vier Zahlen mit den 
# Grundrechenarten (+, -, *, /) zu kombinieren,
# um 24 zu erhalten. 
# Jede Zahl muss genau einmal verwendet werden, 
# die Reihenfolge der Zahlen kann beliebig sein.
# Gewinner ist, wer zuerst ein korektes Ergebnis liefert.

# ---------
# ---------
# ---------

import os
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
multiplayer_score = []
player_times = {"Runde": round_number, "Zeit": round_time}
multiplayer_times = {"Spieler": player_number, "Spielerzeit": player_time}



# Funktionen:
rule_explanation = "Make 24 ist ein Spiel, bei dem vier Zahlen von 1 bis 9 gegeben werden. Ziel ist es, diese vier Zahlen mit den Grundrechenarten (+, -, *, /) zu kombinieren, um 24 zu erhalten. Jede Zahl muss genau einmal verwendet werden, die Reihenfolge der Zahlen kann beliebig sein. Gewinner ist, wer zuerst ein korrektes Ergebnis liefert.\n Wenn nur eine Person spielt, wird versucht, das eigene Ergebnis zu verbessern."

# Anzeige leeren:
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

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

# Spielzug Solo Spiel:
def play_round():
    numbers, sample_solution = get_solvable_numbers()
    print(f"Die Zahlen sind: {numbers}")
    start_time = time.time()

    while True:
        user_input = input("Bitte gib deine Berechnung ein (oder 'aufgeben'): ").strip().lower()
        if user_input == "aufgeben":
            print(f"Eine mögliche Lösung wäre gewesen: {sample_solution}")
            return  

        if not used_exact_numbers(user_input, numbers):
            print(f"Bitte verwende genau diese vier Zahlen: {numbers}")
            continue

        try:
            result = eval(user_input)

        except Exception as e:
            print(f"Ungültige Berechnung: {e}")
            continue

        if abs(result - 24) < 1e-9:
           end_time = time.time()
           player_time = end_time - start_time
           print(f"Herzlichen Glückwunsch! Du hast 24 in {player_time:.2f} Sekunden erreicht.")
                
        if player_score:
           best_time = min(score["Zeit"] for score in player_score)
           if player_time < best_time:
              print(f"Neue Bestzeit! Vorher: {best_time:.2f} Sekunden.")
           else:
              print(f"Deine bisher beste Zeit ist {best_time:.2f} Sekunden.")
                
           player_score.append({"Runde": round_number, "Zeit": player_time})
           return 
        else:
            print(f"Dein Ergebnis ist {result}. Du liegst {abs(result - 24):.2f} von 24 entfernt. Versuche es erneut!")

#Spielzug Multiplayer Spiel:
def player_round(current_player):
    numbers, sample_solution = get_solvable_numbers()
    print(f"Die Zahlen für Spieler {current_player} sind: {numbers}")
    start_time = time.time()

    while True:
        user_input = input("Bitte gib deine Berechnung ein (oder 'aufgeben'): ").strip().lower()
        if user_input == "aufgeben":
            print(f"Eine mögliche Lösung wäre gewesen: {sample_solution}")
            multiplayer_score.append({"Spieler": {current_player}, "Spielerzeit": None})
            return  

        if not used_exact_numbers(user_input, numbers):
            print(f"Bitte verwende genau diese vier Zahlen: {numbers}")
            continue

        try:
            result = eval(user_input)

        except Exception as e:
            print(f"Ungültige Berechnung: {e}")
            continue

        if abs(result - 24) < 1e-9:
           end_time = time.time()
           multiplayer_time= end_time - start_time
           print(f"Herzlichen Glückwunsch Spieler {current_player} du hast 24 in {multiplayer_time:.2f} Sekunden erreicht.")
                
           valid_scores = [s for s in multiplayer_score if s["Spielerzeit"] is not None]
           
           if valid_scores:
              best_entry = min(valid_scores, key=lambda x: x["Spielerzeit"])
              if multiplayer_time < best_entry['Spielerzeit']:
                 print(f"Neue Bestzeit! Vorher: {best_entry['Spielerzeit']:.2f} Sekunden von Spieler {best_entry['Spieler']}.")
              else:
                 print(f"Die bisher beste Zeit ist {best_entry['Spielerzeit']:.2f} Sekunden von Spieler {best_entry['Spieler']}.")
                
           multiplayer_score.append({"Spieler": current_player, "Spielerzeit": multiplayer_time})
           return 
        else:
           print(f"Dein Ergebnis ist {result}. Du liegst {abs(result - 24):.2f} von 24 entfernt. Versuche es erneut!")


print("Willkommen zu Make 24!")

# Menü und Spielschleife:
while True:

    print("-------------------------------")
    print("Hauptmenü:")
    menu_input = input(" Gib 'weiter' oder 'w' zum Spielen, \n 'ergebnisse' oder 'e' für die Ergebnisse oder \n 'beenden' oder 'b' zum Verlassen ein: ").strip().lower()
    print("-------------------------------")

   # Spiel im Hauptmenü beenden:
    if menu_input in ["beenden", "b"]:
        print("Spiel wird beendet. Auf Wiedersehen!")
        break
    
    # Ergebnisse anzeigen:
    elif menu_input in ["ergebnisse", "e"]:
        print("\n--- Bisherige Ergebnisse ---")
        
        if player_score:
            print("\nSolo-Modus:")
            for entry in player_score:
                print(f"  Runde {entry['Runde']}: {entry['Zeit']:.2f} Sekunden")
        
        if multiplayer_score:
            print("\nMultiplayer-Modus:")
            for entry in multiplayer_score:
                if entry["Spielerzeit"] is not None:
                    print(f"  Spieler {entry['Spieler']}: {entry['Spielerzeit']:.2f} Sekunden")
                else:
                    print(f"  Spieler {entry['Spieler']}: Aufgegeben")
        
        if not player_score and not multiplayer_score:
            print("Es wurden noch keine Spiele gespielt.")

        continue
        
    # Spieleranzahl abfragen:
    elif menu_input in ["weiter", "w"]:
        count_input = input("Bitte Anzahl der Spieler eingeben (oder 'b' um das Spiel zu beenden): ")
            
        if count_input in ["beenden", "b"]:
            print("Spiel wird beendet. Auf Wiedersehen!")
            break

        try:
           player_count = int(count_input)
           if player_count < 1:
                print("Bitte mindestens 1 Spieler eingeben!")

        except ValueError:
            print("Ungültige Eingabe. Bitte gib eine Zahl ein oder 'b' um das Spiel zu beenden.")
        continue

    else:
        print("Ungültige Eingabe! Bitte 'weiter' (w) oder 'beenden' (b) eingeben.")
        continue


    rule_question =str(input("Sollen die Regeln erklärt werden? (j/n): "))
    if rule_question.lower() == "j":
        print(rule_explanation)

    start = input("Gib 's' ein, um zu starten oder 'm' um zurück ins Hauptmenü zu kommen: ").strip().lower()
    if start != "s":
        continue

    print("Es geht los!")


    # Spielstart:

    round_number = 0
  

    # Solo-Spiel:
    if player_count == 1:
        while True:
            round_number += 1
            clear_screen()
            print("-------------------------------")
            print(f"\n Runde {round_number}:")
            play_round()

            play_again = input("\n Möchtest du noch eine Runde spielen? (j/n): ").strip().lower()
            if play_again != "j":
                if player_score:
                    best_time = min(score["Zeit"] for score in player_score)
                    print(f"Dein Highscore war: {best_time:.2f} Sekunden. Bis zum nächsten Mal!")

                print("Danke fürs Spielen! Zurück zum Hauptmenü...")
                break
        
    # Multiplayer-Modus:
    elif player_count > 1:
        while True:
            round_number += 1

            # Spieler 1 bis Spieler n spielen einmal pro Runde:
            for current_player in range(1, player_count + 1):
                clear_screen()
                print("-------------------------------")
                print(f"\n Runde {round_number} beginnt!")
                print(f"\n Spieler {current_player} ist dran:")
                player_round(current_player)

            # Warten auf Bestätigung, dass alle Spieler bereit sind:
                if current_player < player_count:
                    input(f"\n Drücke Enter, wenn Spieler {current_player + 1} bereit ist...")
                else:
                    input("\n Drücke Enter für die Rundenauswertung...")

            clear_screen()
            valid_scores = [s for s in multiplayer_score if s["Spielerzeit"] is not None]
            if valid_scores:
                winner = min(valid_scores, key=lambda x: x["Spielerzeit"])
                print(f"\n Aktueller Gesamtführender: Spieler {winner['Spieler']} mit {winner['Spielerzeit']:.2f} Sekunden!")

            play_again = input("\n Wollt ihr noch eine Runde spielen? (j/n): ").strip().lower()
            if play_again != "j":
                print("Danke fürs Spielen! Zurück zum Hauptmenü...")
                break


       