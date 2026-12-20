# Importa la libreria standard Tkinter per creare l'interfaccia grafica (finestre, pulsanti, frame)
import tkinter as tk
# Import the function that builds and starts the gameplay screen from menu.py
from menu import avvia_schermata_gioco

class MenuGioco:
	"""Main controller class managing the application window and screen transitions."""
	def __init__(self, root):
		# Store a reference to the root window so all class methods can access it
		self.root = root
		# Set the title displayed in the window's top bar
		self.root.title("Schiaccia la Talpa")
		# Set the window dimensions in pixels (width x height)
		self.root.geometry("600x450")
		# Create a dark-themed container Frame (#1e1e2e) that holds all active screens
		self.contenitore = tk.Frame(self.root, bg="#1e1e2e")
		# Expand the container frame to fill all available space inside the window
		self.contenitore.pack(fill="both", expand=True)
		# Immediately render the main menu screen when the app launches
		self.mostra_menu()


	def pulisci(self):
		"""Removes all active widgets currently inside the container frame."""
		# Iterate through every child widget (buttons, labels, frames) inside self.contenitore
		for w in self.contenitore.winfo_children():
			# Destroy each widget to completely clear the screen before switching views
			w.destroy()

	def mostra_menu(self):
		"""Builds and displays the initial menu screen with the Play button."""
		# Clear any widgets left over from a previous screen (e.g., returning from a game)
		self.pulisci()
		# Create and place the centered Play button
		tk.Button(
			self.contenitore,
			text="GIOCA", # Button label text
			command=self.vai_al_gioco, # Callback function executed when clicked
			font=("Courier", 16), # Font family and size
			bg="#313244", # Button background color
			fg="#cdd6f4", # Button text color
			bd=0, # Remove default 3D button border
			pady=10, # Vertical internal padding
			padx=30 # Horizontal internal padding
		).pack(pady=150) # Place the button with 180px vertical margin

	def vai_al_gioco(self):
		"""Transitions from the main menu to the active gameplay screen."""
		# Clear the Play button from the screen
		self.pulisci()
		# Launch the game screen, passing the container and the callback to return to the menu
		avvia_schermata_gioco(self.contenitore, self.mostra_menu)

# Entry point: runs only when this script is executed directly
if __name__ == "__main__":
	# Create the main operating system window
	root = tk.Tk()
	# Initialize the game application inside the root window
	MenuGioco(root)
	# Start the Tkinter event loop to keep the window open and listen for user input
	root.mainloop()