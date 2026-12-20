## ⏱️ What's New: 2-Minute Timer Master Thread (`menu.py`)

To give each match a clear start and end, a dedicated **Timer Master thread** (`timer_master`) has been added. It runs independently from the `ThreadPoolExecutor` mole workers so the countdown never competes for a worker slot.

Below is a line-by-line breakdown of how the timer master works:

### 1. State Variables & Timer UI
* **`tempo_rimanente = 120`**: Initializes the total match duration in seconds (**2 minutes**).
* **`label_stato` & `label_timer`**: Stores references to the top status header (`"Partita in corso!"`) and the live countdown label (`"Tempo: 02:00"`) so their text and colors can be updated dynamically as the match progresses.

### 2. Dedicated Master Thread (`timer_master`)
* **`threading.Thread(target=timer_master, daemon=True).start()`**: Launches `timer_master` as a separate daemon thread immediately when the game screen opens.
* **`while gioco_attivo and tempo_rimanente > 0:`**: Loops once per second (`time.sleep(1)`) as long as time remains and the player hasn't manually exited to the menu.
* **`minuti, secondi = divmod(tempo_rimanente, 60)`**: Converts the remaining integer seconds into minutes and seconds, formatting them cleanly into `MM:SS` (`f"Tempo: {minuti:02d}:{secondi:02d}"`).
* **`contenitore.after(0, lambda ...: aggiorna_timer_ui(txt, rem))`**: Schedules the label update safely on Tkinter's main GUI thread.

### 3. Visual Urgency & End-of-Match Cleanup
* **`aggiorna_timer_ui(testo_timer, rem)`**: Updates `label_timer` on the main thread and switches its text color to alert red (`#f38ba8`) during the **final 10 seconds** (`rem <= 10`).
* **Automatic Expiration Handling**: When `tempo_rimanente` reaches `0`:
  * Sets `gioco_attivo = False` so all background mole workers exit their loops.
  * Clears `buche_occupate` under `with lock:` and calls `pool.shutdown(wait=False)` to release worker resources.
  * Triggers `fine_partita_ui()` via `contenitore.after(0, ...)`.
* **`fine_partita_ui()`**: Updates the header to `"Tempo scaduto!"`, locks the timer at `"Tempo: 00:00"`, resets all 9 buttons to empty holes, and sets `state="disabled"` so no further clicks register after the match ends.
* **`buca_cliccata` Guard (`if not gioco_attivo: return`)**: Adds an early-exit check at the top of the click handler to ignore any late clicks once the timer expires.

ps:make sure that both files (menu.py and main.py) are in the same folder for the code to work
