import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import random
from tkinter import font
import threading
import time

class EpicQuestGUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("🏰 Epic Quest Adventure 🏰")
        self.root.geometry("1400x900")
        self.root.configure(bg='#1a1a2e')
        self.root.resizable(True, True)
        
        # Game data
        self.enemies = ["goblin", "skeleton", "orc", "dragon"]
        self.items = ["potion", "sword", "shield", "gold"]
        self.quest_types = ["hunt", "collect"]
        self.player = None
        self.available_quests = []
        
        # Color scheme
        self.colors = {
            'bg_primary': '#1a1a2e',
            'bg_secondary': '#16213e',
            'accent_purple': '#e94560',
            'accent_gold': '#f39c12',
            'accent_blue': '#3498db',
            'accent_green': '#2ecc71',
            'text_white': '#ecf0f1',
            'text_gray': '#95a5a6',
            'gradient_start': '#667eea',
            'gradient_end': '#764ba2'
        }
        
        # Initialize fonts
        self.setup_fonts()
        
        # Setup styles
        self.setup_styles()
        
        # Start with welcome screen
        self.show_welcome_screen()
        
    def setup_fonts(self):
        """Setup custom fonts"""
        self.title_font = font.Font(family="Helvetica", size=32, weight="bold")
        self.header_font = font.Font(family="Helvetica", size=16, weight="bold")
        self.normal_font = font.Font(family="Helvetica", size=12)
        self.small_font = font.Font(family="Helvetica", size=10)
        
    def setup_styles(self):
        """Setup ttk styles"""
        style = ttk.Style()
        
        # Configure button styles
        style.configure('Action.TButton',
                       background=self.colors['accent_purple'],
                       foreground=self.colors['text_white'],
                       font=self.header_font,
                       borderwidth=0,
                       focuscolor='none')
        
        style.configure('Quest.TButton',
                       background=self.colors['accent_blue'],
                       foreground=self.colors['text_white'],
                       font=self.normal_font,
                       borderwidth=0)
        
        style.configure('Success.TButton',
                       background=self.colors['accent_green'],
                       foreground=self.colors['text_white'],
                       font=self.normal_font,
                       borderwidth=0)
        
    def show_welcome_screen(self):
        """Display the welcome screen"""
        self.welcome_frame = tk.Frame(self.root, bg=self.colors['bg_primary'])
        self.welcome_frame.pack(fill=tk.BOTH, expand=True)
        
        # Create gradient background effect
        canvas = tk.Canvas(self.welcome_frame, bg=self.colors['bg_primary'], highlightthickness=0)
        canvas.pack(fill=tk.BOTH, expand=True)
        
        # Add animated title
        title_frame = tk.Frame(canvas, bg=self.colors['bg_secondary'], bd=5, relief='raised')
        title_frame.place(relx=0.5, rely=0.3, anchor='center')
        
        title_label = tk.Label(title_frame, 
                              text="🏰 EPIC QUEST ADVENTURE 🏰",
                              font=self.title_font,
                              fg=self.colors['accent_gold'],
                              bg=self.colors['bg_secondary'],
                              padx=40, pady=20)
        title_label.pack()
        
        # Subtitle
        subtitle_label = tk.Label(canvas,
                                 text="✨ Embark on a legendary journey filled with quests, battles, and treasures! ✨",
                                 font=self.header_font,
                                 fg=self.colors['text_white'],
                                 bg=self.colors['bg_primary'])
        subtitle_label.place(relx=0.5, rely=0.45, anchor='center')
        
        # Input frame
        input_frame = tk.Frame(canvas, bg=self.colors['bg_secondary'], bd=3, relief='raised')
        input_frame.place(relx=0.5, rely=0.6, anchor='center')
        
        tk.Label(input_frame,
                text="🧙‍♂️ Enter your hero's name:",
                font=self.header_font,
                fg=self.colors['accent_blue'],
                bg=self.colors['bg_secondary']).pack(pady=10)
        
        self.name_entry = tk.Entry(input_frame,
                                  font=self.header_font,
                                  bg=self.colors['text_white'],
                                  fg=self.colors['bg_primary'],
                                  width=20,
                                  justify='center',
                                  bd=0)
        self.name_entry.pack(pady=10, padx=20)
        self.name_entry.bind('<Return>', lambda e: self.start_game())
        
        start_button = tk.Button(input_frame,
                               text="🚀 BEGIN ADVENTURE! 🚀",
                               command=self.start_game,
                               font=self.header_font,
                               bg=self.colors['accent_purple'],
                               fg=self.colors['text_white'],
                               activebackground=self.colors['accent_gold'],
                               activeforeground=self.colors['bg_primary'],
                               bd=0,
                               pady=10,
                               cursor='hand2')
        start_button.pack(pady=20, padx=20, fill=tk.X)
        
        # Focus on entry
        self.name_entry.focus()
        
    def start_game(self):
        """Start the game with player name"""
        name = self.name_entry.get().strip()
        if not name:
            messagebox.showwarning("Invalid Name", "Please enter your hero's name!")
            return
            
        self.player = self.create_player(name)
        self.available_quests = [self.generate_quest(self.player["level"]) for _ in range(3)]
        
        # Destroy welcome screen
        self.welcome_frame.destroy()
        
        # Create main game interface
        self.create_main_interface()
        
        # Show welcome message
        self.add_log_message(f"🎉 Welcome, {name}! Your epic adventure begins now!", self.colors['accent_gold'])
        
    def create_player(self, name):
        """Create a new player"""
        return {
            "name": name, "level": 1, "exp": 0, "next_level": 100,
            "gold": 50, "inventory": {item: 0 for item in self.items},
            "quests": [], "completed": 0
        }
        
    def generate_quest(self, level):
        """Generate a random quest"""
        quest_level = max(1, level + random.randint(-2, 2))
        exp_reward = 50 * quest_level + random.randint(-100, 100)
        gold_reward = 25 * quest_level + random.randint(-50, 50)
        quest_type = random.choice(self.quest_types)
        
        if quest_type == "hunt":
            target = random.choice(self.enemies)
            return {
                "title": f"Hunt {target}s", "type": quest_type, "target": target,
                "needed": random.randint(2, 4), "current": 0,
                "exp": exp_reward, "gold": gold_reward, "level": quest_level,
                "status": "available"
            }
        else:
            target = random.choice(self.items)
            return {
                "title": f"Collect {target}s", "type": quest_type, "target": target,
                "needed": random.randint(3, 5), "current": 0,
                "exp": exp_reward, "gold": gold_reward, "level": quest_level,
                "status": "available"
            }
    
    def create_main_interface(self):
        """Create the main game interface"""
        # Main container
        main_frame = tk.Frame(self.root, bg=self.colors['bg_primary'])
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Title bar
        self.create_title_bar(main_frame)
        
        # Player stats panel
        self.create_player_stats(main_frame)
        
        # Action buttons
        self.create_action_buttons(main_frame)
        
        # Content area with notebook
        self.create_content_area(main_frame)
        
        # Adventure log
        self.create_adventure_log(main_frame)
        
        # Initial UI update
        self.update_ui()
        
    def create_title_bar(self, parent):
        """Create the title bar"""
        title_frame = tk.Frame(parent, bg=self.colors['bg_secondary'], bd=3, relief='raised')
        title_frame.pack(fill=tk.X, pady=(0, 10))
        
        title_label = tk.Label(title_frame,
                              text="🏰 EPIC QUEST ADVENTURE 🏰",
                              font=self.title_font,
                              fg=self.colors['accent_gold'],
                              bg=self.colors['bg_secondary'])
        title_label.pack(pady=15)
        
    def create_player_stats(self, parent):
        """Create player statistics display"""
        stats_frame = tk.Frame(parent, bg=self.colors['bg_secondary'], bd=3, relief='raised')
        stats_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Stats grid
        stats_grid = tk.Frame(stats_frame, bg=self.colors['bg_secondary'])
        stats_grid.pack(pady=15)
        
        # Player name
        self.name_label = tk.Label(stats_grid,
                                  text="Hero: Unknown",
                                  font=self.header_font,
                                  fg=self.colors['accent_purple'],
                                  bg=self.colors['bg_secondary'])
        self.name_label.grid(row=0, column=0, padx=20, pady=5)
        
        # Level
        self.level_label = tk.Label(stats_grid,
                                   text="Level: 1",
                                   font=self.header_font,
                                   fg=self.colors['accent_blue'],
                                   bg=self.colors['bg_secondary'])
        self.level_label.grid(row=0, column=1, padx=20, pady=5)
        
        # Gold
        self.gold_label = tk.Label(stats_grid,
                                  text="💰 Gold: 50",
                                  font=self.header_font,
                                  fg=self.colors['accent_gold'],
                                  bg=self.colors['bg_secondary'])
        self.gold_label.grid(row=0, column=2, padx=20, pady=5)
        
        # Completed quests
        self.completed_label = tk.Label(stats_grid,
                                       text="📜 Completed: 0",
                                       font=self.header_font,
                                       fg=self.colors['accent_green'],
                                       bg=self.colors['bg_secondary'])
        self.completed_label.grid(row=0, column=3, padx=20, pady=5)
        
        # Experience bar
        exp_frame = tk.Frame(stats_frame, bg=self.colors['bg_secondary'])
        exp_frame.pack(pady=10)
        
        tk.Label(exp_frame,
                text="⭐ Experience:",
                font=self.normal_font,
                fg=self.colors['text_white'],
                bg=self.colors['bg_secondary']).pack()
        
        self.exp_canvas = tk.Canvas(exp_frame, width=400, height=25, 
                                   bg=self.colors['bg_primary'], highlightthickness=0)
        self.exp_canvas.pack(pady=5)
        
        self.exp_text = tk.Label(exp_frame,
                                text="0 / 100 EXP",
                                font=self.small_font,
                                fg=self.colors['text_gray'],
                                bg=self.colors['bg_secondary'])
        self.exp_text.pack()
        
    def create_action_buttons(self, parent):
        """Create action buttons"""
        button_frame = tk.Frame(parent, bg=self.colors['bg_primary'])
        button_frame.pack(fill=tk.X, pady=(0, 10))
        
        buttons_data = [
            ("⚔️ BATTLE", self.battle, self.colors['accent_purple']),
            ("🗺️ EXPLORE", self.explore, self.colors['accent_green']),
            ("📜 QUESTS", self.show_quests_tab, self.colors['accent_blue']),
            ("🎒 INVENTORY", self.show_inventory_tab, self.colors['accent_gold'])
        ]
        
        for i, (text, command, color) in enumerate(buttons_data):
            btn = tk.Button(button_frame,
                           text=text,
                           command=command,
                           font=self.header_font,
                           bg=color,
                           fg=self.colors['text_white'],
                           activebackground=self.colors['text_white'],
                           activeforeground=color,
                           bd=0,
                           pady=10,
                           cursor='hand2')
            btn.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=5)
            
            # Add hover effects
            self.add_button_hover_effect(btn, color)
    
    def add_button_hover_effect(self, button, original_color):
        """Add hover effect to buttons"""
        def on_enter(e):
            button.config(bg=self.colors['text_white'], fg=original_color)
            
        def on_leave(e):
            button.config(bg=original_color, fg=self.colors['text_white'])
            
        button.bind("<Enter>", on_enter)
        button.bind("<Leave>", on_leave)
        
    def create_content_area(self, parent):
        """Create tabbed content area"""
        content_frame = tk.Frame(parent, bg=self.colors['bg_primary'])
        content_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        # Create notebook for tabs
        style = ttk.Style()
        style.configure('TNotebook', background=self.colors['bg_primary'], borderwidth=0)
        style.configure('TNotebook.Tab', 
                       background=self.colors['bg_secondary'],
                       foreground=self.colors['text_white'],
                       padding=[20, 10])
        
        self.notebook = ttk.Notebook(content_frame)
        self.notebook.pack(fill=tk.BOTH, expand=True)
        
        # Quests tab
        self.quests_frame = tk.Frame(self.notebook, bg=self.colors['bg_secondary'])
        self.notebook.add(self.quests_frame, text="📜 Quests")
        self.setup_quests_tab()
        
        # Inventory tab
        self.inventory_frame = tk.Frame(self.notebook, bg=self.colors['bg_secondary'])
        self.notebook.add(self.inventory_frame, text="🎒 Inventory")
        self.setup_inventory_tab()
        
    def setup_quests_tab(self):
        """Setup the quests tab"""
        # Active quests section
        active_frame = tk.LabelFrame(self.quests_frame,
                                   text="🎯 Active Quests",
                                   font=self.header_font,
                                   fg=self.colors['accent_blue'],
                                   bg=self.colors['bg_secondary'],
                                   bd=2)
        active_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        self.active_quests_frame = tk.Frame(active_frame, bg=self.colors['bg_secondary'])
        self.active_quests_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Available quests section
        available_frame = tk.LabelFrame(self.quests_frame,
                                      text="📋 Available Quests",
                                      font=self.header_font,
                                      fg=self.colors['accent_gold'],
                                      bg=self.colors['bg_secondary'],
                                      bd=2)
        available_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        self.available_quests_frame = tk.Frame(available_frame, bg=self.colors['bg_secondary'])
        self.available_quests_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
    def setup_inventory_tab(self):
        """Setup the inventory tab"""
        # Title
        title = tk.Label(self.inventory_frame,
                        text="🎒 Hero's Inventory",
                        font=self.header_font,
                        fg=self.colors['accent_gold'],
                        bg=self.colors['bg_secondary'])
        title.pack(pady=10)
        
        # Inventory grid
        self.inventory_grid = tk.Frame(self.inventory_frame, bg=self.colors['bg_secondary'])
        self.inventory_grid.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
    def create_adventure_log(self, parent):
        """Create adventure log"""
        log_frame = tk.LabelFrame(parent,
                                 text="📰 Adventure Log",
                                 font=self.header_font,
                                 fg=self.colors['accent_purple'],
                                 bg=self.colors['bg_secondary'],
                                 bd=3)
        log_frame.pack(fill=tk.X, pady=(0, 5))
        
        # Create text widget with scrollbar
        text_frame = tk.Frame(log_frame, bg=self.colors['bg_secondary'])
        text_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        self.log_text = tk.Text(text_frame,
                               height=6,
                               font=self.normal_font,
                               bg=self.colors['bg_primary'],
                               fg=self.colors['text_white'],
                               wrap=tk.WORD,
                               state=tk.DISABLED,
                               cursor='arrow')
        
        scrollbar = tk.Scrollbar(text_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.log_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.log_text.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.log_text.yview)
        
    def update_ui(self):
        """Update all UI elements"""
        if not self.player:
            return
            
        # Update player stats
        self.name_label.config(text=f"🧙‍♂️ Hero: {self.player['name']}")
        self.level_label.config(text=f"⚡ Level: {self.player['level']}")
        self.gold_label.config(text=f"💰 Gold: {self.player['gold']}")
        self.completed_label.config(text=f"📜 Completed: {self.player['completed']}")
        
        # Update experience bar
        exp_ratio = self.player['exp'] / self.player['next_level']
        self.exp_canvas.delete("all")
        
        # Background
        self.exp_canvas.create_rectangle(0, 0, 400, 25, fill=self.colors['bg_primary'], outline="")
        
        # Progress bar
        if exp_ratio > 0:
            self.exp_canvas.create_rectangle(0, 0, 400 * exp_ratio, 25, 
                                           fill=self.colors['accent_gold'], outline="")
        
        # Border
        self.exp_canvas.create_rectangle(0, 0, 400, 25, fill="", 
                                       outline=self.colors['text_white'], width=2)
        
        self.exp_text.config(text=f"{self.player['exp']} / {self.player['next_level']} EXP")
        
        # Update quests
        self.update_quests()
        
        # Update inventory
        self.update_inventory()
        
    def update_quests(self):
        """Update quest displays"""
        # Clear existing quest widgets
        for widget in self.active_quests_frame.winfo_children():
            widget.destroy()
        for widget in self.available_quests_frame.winfo_children():
            widget.destroy()
            
        # Active quests
        if not self.player['quests']:
            no_quests = tk.Label(self.active_quests_frame,
                               text="No active quests. Accept some from the available list!",
                               font=self.normal_font,
                               fg=self.colors['text_gray'],
                               bg=self.colors['bg_secondary'])
            no_quests.pack(pady=20)
        else:
            for i, quest in enumerate(self.player['quests']):
                self.create_quest_widget(self.active_quests_frame, quest, i, active=True)
        
        # Available quests
        for i, quest in enumerate(self.available_quests):
            self.create_quest_widget(self.available_quests_frame, quest, i, active=False)
            
    def create_quest_widget(self, parent, quest, index, active=True):
        """Create a quest display widget"""
        # Quest frame
        quest_frame = tk.Frame(parent, 
                              bg=self.colors['accent_green'] if quest.get('status') == 'done' else self.colors['bg_primary'],
                              bd=2, relief='raised')
        quest_frame.pack(fill=tk.X, padx=5, pady=3)
        
        # Quest title
        title_color = self.colors['text_white'] if quest.get('status') != 'done' else self.colors['bg_primary']
        title = tk.Label(quest_frame,
                        text=f"🎯 {quest['title']}",
                        font=self.header_font,
                        fg=self.colors['accent_gold'] if active else self.colors['accent_blue'],
                        bg=quest_frame['bg'])
        title.pack(anchor='w', padx=10, pady=2)
        
        # Quest details
        if active:
            status_text = f"Progress: {quest['current']}/{quest['needed']}"
            if quest.get('status') == 'done':
                status_text += " ✅ READY TO TURN IN!"
        else:
            status_text = f"Target: {quest['needed']} {quest['target']}s"
            if quest['level'] > self.player['level']:
                status_text += f" (Requires Level {quest['level']})"
        
        status = tk.Label(quest_frame,
                         text=status_text,
                         font=self.normal_font,
                         fg=title_color,
                         bg=quest_frame['bg'])
        status.pack(anchor='w', padx=10)
        
        # Rewards
        rewards_text = f"💰 {quest['gold']} gold  ⭐ {quest['exp']} exp  📊 Level {quest['level']}"
        rewards = tk.Label(quest_frame,
                          text=rewards_text,
                          font=self.small_font,
                          fg=self.colors['text_gray'] if active else self.colors['accent_gold'],
                          bg=quest_frame['bg'])
        rewards.pack(anchor='w', padx=10, pady=(0, 5))
        
        # Action button
        if active and quest.get('status') == 'done':
            turn_in_btn = tk.Button(quest_frame,
                                  text="🎉 TURN IN QUEST",
                                  command=lambda: self.complete_quest(quest),
                                  font=self.normal_font,
                                  bg=self.colors['accent_green'],
                                  fg=self.colors['text_white'],
                                  bd=0,
                                  cursor='hand2')
            turn_in_btn.pack(anchor='e', padx=10, pady=2)
        elif not active:
            can_accept = quest['level'] <= self.player['level']
            accept_btn = tk.Button(quest_frame,
                                 text="📝 ACCEPT QUEST" if can_accept else f"🔒 LEVEL {quest['level']} REQUIRED",
                                 command=lambda idx=index: self.accept_quest(idx) if can_accept else None,
                                 font=self.normal_font,
                                 bg=self.colors['accent_blue'] if can_accept else self.colors['text_gray'],
                                 fg=self.colors['text_white'],
                                 bd=0,
                                 cursor='hand2' if can_accept else 'arrow')
            accept_btn.pack(anchor='e', padx=10, pady=2)
            
    def update_inventory(self):
        """Update inventory display"""
        # Clear existing inventory widgets
        for widget in self.inventory_grid.winfo_children():
            widget.destroy()
            
        # Create inventory grid
        row, col = 0, 0
        for item, count in self.player['inventory'].items():
            item_frame = tk.Frame(self.inventory_grid,
                                 bg=self.colors['bg_primary'],
                                 bd=2, relief='raised')
            item_frame.grid(row=row, column=col, padx=10, pady=10, sticky='nsew')
            
            # Item icon and name
            item_icons = {'potion': '🧪', 'sword': '⚔️', 'shield': '🛡️', 'gold': '💰'}
            icon = item_icons.get(item, '📦')
            
            tk.Label(item_frame,
                    text=icon,
                    font=self.title_font,
                    bg=self.colors['bg_primary']).pack(pady=5)
            
            tk.Label(item_frame,
                    text=item.capitalize(),
                    font=self.header_font,
                    fg=self.colors['accent_gold'],
                    bg=self.colors['bg_primary']).pack()
            
            tk.Label(item_frame,
                    text=str(count),
                    font=self.header_font,
                    fg=self.colors['text_white'],
                    bg=self.colors['bg_primary']).pack(pady=5)
            
            col += 1
            if col > 3:
                col = 0
                row += 1
                
        # Configure grid weights
        for i in range(4):
            self.inventory_grid.columnconfigure(i, weight=1)
            
    def show_quests_tab(self):
        """Show quests tab"""
        self.notebook.select(0)
        
    def show_inventory_tab(self):
        """Show inventory tab"""
        self.notebook.select(1)
        
    def add_log_message(self, message, color=None):
        """Add message to adventure log"""
        if color is None:
            color = self.colors['text_white']
            
        self.log_text.config(state=tk.NORMAL)
        self.log_text.insert(tk.END, message + "\n")
        
        # Color the last line
        line_start = self.log_text.index("end-2c linestart")
        line_end = self.log_text.index("end-2c lineend")
        
        tag_name = f"color_{len(self.log_text.tag_names())}"
        self.log_text.tag_add(tag_name, line_start, line_end)
        self.log_text.tag_config(tag_name, foreground=color)
        
        self.log_text.config(state=tk.DISABLED)
        self.log_text.see(tk.END)
        
        # Limit log size
        lines = self.log_text.get("1.0", tk.END).split('\n')
        if len(lines) > 50:
            self.log_text.config(state=tk.NORMAL)
            self.log_text.delete("1.0", "2.0")
            self.log_text.config(state=tk.DISABLED)
    
    def add_exp(self, amount):
        """Add experience to player"""
        self.player["exp"] += amount
        self.add_log_message(f"⭐ +{amount} EXP!", self.colors['accent_gold'])
        
        if self.player["exp"] >= self.player["next_level"]:
            self.player["level"] += 1
            self.player["exp"] = 0
            self.player["next_level"] = int(self.player["next_level"] * 1.5)
            self.add_log_message(f"🎉 LEVEL UP! Now level {self.player['level']}! 🎉", 
                               self.colors['accent_purple'])
            
            # Show level up animation
            self.show_level_up_animation()
        
        self.update_ui()
        
    def show_level_up_animation(self):
        """Show level up animation"""
        # Create temporary window for level up
        level_up_window = tk.Toplevel(self.root)
        level_up_window.title("Level Up!")
        level_up_window.geometry("400x200")
        level_up_window.configure(bg=self.colors['accent_purple'])
        level_up_window.resizable(False, False)
        
        # Center the window
        level_up_window.transient(self.root)
        level_up_window.grab_set()
        
        tk.Label(level_up_window,
                text="🎉 LEVEL UP! 🎉",
                font=self.title_font,
                fg=self.colors['text_white'],
                bg=self.colors['accent_purple']).pack(pady=30)
        
        tk.Label(level_up_window,
                text=f"Congratulations! You are now level {self.player['level']}!",
                font=self.header_font,
                fg=self.colors['text_white'],
                bg=self