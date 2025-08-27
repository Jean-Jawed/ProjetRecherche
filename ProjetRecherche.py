import customtkinter as ctk
import tkinter as tk
from tkinter import messagebox, scrolledtext
import requests
import json
import threading
from datetime import datetime
import os

# Configuration de l'apparence
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class ResearchProjectApp:
    def __init__(self):
        self.root = ctk.CTk()
        self.root.title("Projet de Recherche - Générateur Intelligent")
        self.root.geometry("1200x800")
        self.root.minsize(1000, 700)
        
        # Configuration de l'API DeepSeek
        self.api_key = ""
        self.api_url = "https://api.deepseek.com/v1/chat/completions"
        
        # Variables
        self.is_generating = False
        
        self.setup_ui()
        
    def setup_ui(self):
        # Configuration de la grille principale
        self.root.grid_columnconfigure(0, weight=1)
        self.root.grid_rowconfigure(1, weight=1)
        
        # En-tête avec titre et configuration API
        self.create_header()
        
        # Corps principal avec panels
        self.create_main_content()
        
        # Barre de statut
        self.create_status_bar()
        
    def create_header(self):
        header_frame = ctk.CTkFrame(self.root, height=100)
        header_frame.grid(row=0, column=0, sticky="ew", padx=20, pady=(20, 10))
        header_frame.grid_columnconfigure(1, weight=1)
        header_frame.grid_propagate(False)
        
        # Titre principal
        title_label = ctk.CTkLabel(
            header_frame, 
            text="🔬 Générateur de Projets de Recherche",
            font=ctk.CTkFont(size=32, weight="bold")
        )
        title_label.grid(row=0, column=0, columnspan=3, pady=10)
        
        # Configuration API
        api_label = ctk.CTkLabel(header_frame, text="Clé API DeepSeek:", font=ctk.CTkFont(size=14))
        api_label.grid(row=1, column=0, padx=(20, 10), pady=10, sticky="w")
        
        self.api_entry = ctk.CTkEntry(
            header_frame, 
            placeholder_text="sk-...", 
            show="*",
            width=300
        )
        self.api_entry.grid(row=1, column=1, padx=10, pady=10, sticky="ew")
        
        test_api_btn = ctk.CTkButton(
            header_frame,
            text="Tester API",
            command=self.test_api,
            width=100
        )
        test_api_btn.grid(row=1, column=2, padx=(10, 20), pady=10)
        
    def create_main_content(self):
        main_frame = ctk.CTkFrame(self.root)
        main_frame.grid(row=1, column=0, sticky="nsew", padx=20, pady=10)
        main_frame.grid_columnconfigure(0, weight=1)
        main_frame.grid_columnconfigure(1, weight=1)
        main_frame.grid_rowconfigure(0, weight=1)
        
        # Panel gauche - Saisie de l'offre d'emploi
        self.create_input_panel(main_frame)
        
        # Panel droit - Résultat du projet de recherche
        self.create_output_panel(main_frame)
        
    def create_input_panel(self, parent):
        input_frame = ctk.CTkFrame(parent)
        input_frame.grid(row=0, column=0, sticky="nsew", padx=(0, 10))
        input_frame.grid_columnconfigure(0, weight=1)
        input_frame.grid_rowconfigure(1, weight=1)
        
        # En-tête du panel
        input_header = ctk.CTkLabel(
            input_frame,
            text="📋 Offre d'Emploi",
            font=ctk.CTkFont(size=20, weight="bold")
        )
        input_header.grid(row=0, column=0, pady=20)
        
        # Zone de texte pour l'offre d'emploi
        self.job_text = ctk.CTkTextbox(
            input_frame,
            font=ctk.CTkFont(size=12),
            wrap="word"
        )
        self.job_text.grid(row=1, column=0, sticky="nsew", padx=20, pady=(0, 20))
        self.job_text.insert("1.0", "Collez ici l'offre d'emploi de recherche...\n\nExemple:\n- Domaine de recherche\n- Compétences requises\n- Objectifs du poste\n- Méthodologies attendues")
        
        # Boutons d'action
        button_frame = ctk.CTkFrame(input_frame, fg_color="transparent")
        button_frame.grid(row=2, column=0, sticky="ew", padx=20, pady=(0, 20))
        button_frame.grid_columnconfigure(0, weight=1)
        button_frame.grid_columnconfigure(1, weight=1)
        
        clear_btn = ctk.CTkButton(
            button_frame,
            text="🗑️ Effacer",
            command=self.clear_input,
            fg_color="transparent",
            border_width=2
        )
        clear_btn.grid(row=0, column=0, padx=(0, 10), pady=10, sticky="ew")
        
        self.generate_btn = ctk.CTkButton(
            button_frame,
            text="🚀 Générer le Projet",
            command=self.generate_project,
            height=40,
            font=ctk.CTkFont(size=14, weight="bold")
        )
        self.generate_btn.grid(row=0, column=1, padx=(10, 0), pady=10, sticky="ew")
        
    def create_output_panel(self, parent):
        output_frame = ctk.CTkFrame(parent)
        output_frame.grid(row=0, column=1, sticky="nsew", padx=(10, 0))
        output_frame.grid_columnconfigure(0, weight=1)
        output_frame.grid_rowconfigure(1, weight=1)
        
        # En-tête du panel avec options
        header_frame = ctk.CTkFrame(output_frame, fg_color="transparent")
        header_frame.grid(row=0, column=0, sticky="ew", pady=20)
        header_frame.grid_columnconfigure(0, weight=1)
        
        output_header = ctk.CTkLabel(
            header_frame,
            text="📊 Projet de Recherche Généré",
            font=ctk.CTkFont(size=20, weight="bold")
        )
        output_header.grid(row=0, column=0, pady=(0, 10))
        
        # Zone de résultat
        self.result_text = ctk.CTkTextbox(
            output_frame,
            font=ctk.CTkFont(size=12),
            wrap="word"
        )
        self.result_text.grid(row=1, column=0, sticky="nsew", padx=20, pady=(0, 20))
        self.result_text.insert("1.0", "Le projet de recherche apparaîtra ici...\n\n✨ Utilisez l'IA pour générer un projet innovant et adapté à l'offre d'emploi")
        
        # Boutons d'export
        export_frame = ctk.CTkFrame(output_frame, fg_color="transparent")
        export_frame.grid(row=2, column=0, sticky="ew", padx=20, pady=(0, 20))
        export_frame.grid_columnconfigure(0, weight=1)
        export_frame.grid_columnconfigure(1, weight=1)
        
        copy_btn = ctk.CTkButton(
            export_frame,
            text="📋 Copier",
            command=self.copy_result,
            fg_color="transparent",
            border_width=2
        )
        copy_btn.grid(row=0, column=0, padx=(0, 10), pady=10, sticky="ew")
        
        save_btn = ctk.CTkButton(
            export_frame,
            text="💾 Sauvegarder",
            command=self.save_result,
            fg_color="transparent",
            border_width=2
        )
        save_btn.grid(row=0, column=1, padx=(10, 0), pady=10, sticky="ew")
        
    def create_status_bar(self):
        self.status_frame = ctk.CTkFrame(self.root, height=40)
        self.status_frame.grid(row=2, column=0, sticky="ew", padx=20, pady=(10, 20))
        self.status_frame.grid_columnconfigure(0, weight=1)
        self.status_frame.grid_propagate(False)
        
        self.status_label = ctk.CTkLabel(
            self.status_frame,
            text="Prêt - Configurez votre clé API DeepSeek",
            font=ctk.CTkFont(size=12)
        )
        self.status_label.grid(row=0, column=0, padx=20, pady=10, sticky="w")
        
        # Barre de progression
        self.progress = ctk.CTkProgressBar(self.status_frame, width=200)
        self.progress.grid(row=0, column=1, padx=20, pady=10, sticky="e")
        self.progress.set(0)
        
    def test_api(self):
        """Test de la connexion à l'API DeepSeek"""
        api_key = self.api_entry.get().strip()
        if not api_key:
            messagebox.showerror("Erreur", "Veuillez saisir votre clé API DeepSeek")
            return
            
        self.api_key = api_key
        self.update_status("Test de l'API en cours...")
        
        def test_thread():
            try:
                headers = {
                    'Authorization': f'Bearer {self.api_key}',
                    'Content-Type': 'application/json'
                }
                
                data = {
                    "model": "deepseek-chat",
                    "messages": [{"role": "user", "content": "Hello"}],
                    "max_tokens": 10
                }
                
                response = requests.post(self.api_url, headers=headers, json=data, timeout=10)
                
                if response.status_code == 200:
                    self.root.after(0, lambda: self.update_status("✅ API connectée avec succès"))
                    self.root.after(0, lambda: messagebox.showinfo("Succès", "Connexion API réussie !"))
                else:
                    error_msg = f"Erreur API: {response.status_code}"
                    self.root.after(0, lambda: self.update_status(f"❌ {error_msg}"))
                    self.root.after(0, lambda: messagebox.showerror("Erreur API", error_msg))
                    
            except Exception as e:
                error_msg = f"Erreur de connexion: {str(e)}"
                self.root.after(0, lambda: self.update_status(f"❌ {error_msg}"))
                self.root.after(0, lambda: messagebox.showerror("Erreur", error_msg))
        
        threading.Thread(target=test_thread, daemon=True).start()
        
    def generate_project(self):
        """Génération du projet de recherche"""
        if self.is_generating:
            return
            
        # Vérifications préliminaires
        if not self.api_key:
            messagebox.showerror("Erreur", "Veuillez configurer et tester votre clé API")
            return
            
        job_offer = self.job_text.get("1.0", tk.END).strip()
        if not job_offer or job_offer == "Collez ici l'offre d'emploi de recherche...":
            messagebox.showerror("Erreur", "Veuillez saisir une offre d'emploi")
            return
        
        self.is_generating = True
        self.generate_btn.configure(text="⏳ Génération...", state="disabled")
        self.update_status("Analyse de l'offre en cours...")
        self.progress.set(0.2)
        
        def generate_thread():
            try:
                # Prompt sophistiqué pour DeepSeek
                prompt = f"""En tant qu'expert en recherche scientifique, analysez cette offre d'emploi et créez un projet de recherche innovant et pertinent.

OFFRE D'EMPLOI:
{job_offer}

Générez un projet de recherche structuré qui inclut:

1. **TITRE DU PROJET** (accrocheur et précis)

2. **CONTEXTE ET ENJEUX**
   - Problématique scientifique actuelle
   - Importance sociétale/économique
   - Lacunes dans la littérature

3. **OBJECTIFS**
   - Objectif principal (ambitieux mais réalisable)
   - Objectifs secondaires (2-3 objectifs spécifiques)

4. **APPROCHE MÉTHODOLOGIQUE**
   - Méthodes innovantes proposées
   - Technologies/outils à utiliser
   - Plan expérimental détaillé

5. **INNOVATION ET ORIGINALITÉ**
   - Aspects novateurs du projet
   - Avancées scientifiques attendues
   - Potentiel de brevetabilité

6. **IMPACT ATTENDU**
   - Retombées scientifiques
   - Applications pratiques
   - Bénéfices sociétaux

7. **COLLABORATION ET PARTENARIATS**
   - Équipes/laboratoires partenaires suggérés
   - Expertises complémentaires nécessaires

8. **PLANNING ET JALONS** (sur 3 ans)
   - Phases principales du projet
   - Livrables intermédiaires
   - Indicateurs de succès

9. **BUDGET ESTIMATIF**
   - Principales catégories de dépenses
   - Justification des coûts

Le projet doit être:
- Scientifiquement rigoureux et ambitieux
- Aligné avec les exigences de l'offre
- Innovant et différenciant
- Réalisable dans le contexte donné
- Susceptible d'obtenir des financements

Rédigez en français avec un style professionnel et engageant."""

                self.root.after(0, lambda: self.progress.set(0.4))
                self.root.after(0, lambda: self.update_status("Génération du projet par IA..."))
                
                headers = {
                    'Authorization': f'Bearer {self.api_key}',
                    'Content-Type': 'application/json'
                }
                
                data = {
                    "model": "deepseek-chat",
                    "messages": [{"role": "user", "content": prompt}],
                    "max_tokens": 4000,
                    "temperature": 0.7,
                    "top_p": 0.9
                }
                
                response = requests.post(self.api_url, headers=headers, json=data, timeout=60)
                
                self.root.after(0, lambda: self.progress.set(0.8))
                
                if response.status_code == 200:
                    result = response.json()
                    generated_text = result['choices'][0]['message']['content']
                    
                    # Formatage et amélioration du texte
                    formatted_text = self.format_research_project(generated_text)
                    
                    self.root.after(0, lambda: self.display_result(formatted_text))
                    self.root.after(0, lambda: self.progress.set(1.0))
                    self.root.after(0, lambda: self.update_status("✅ Projet généré avec succès"))
                    
                else:
                    error_msg = f"Erreur API: {response.status_code} - {response.text}"
                    self.root.after(0, lambda: self.update_status(f"❌ {error_msg}"))
                    self.root.after(0, lambda: messagebox.showerror("Erreur API", error_msg))
                    
            except Exception as e:
                error_msg = f"Erreur lors de la génération: {str(e)}"
                self.root.after(0, lambda: self.update_status(f"❌ {error_msg}"))
                self.root.after(0, lambda: messagebox.showerror("Erreur", error_msg))
                
            finally:
                self.root.after(0, lambda: self.reset_generate_button())
                self.root.after(0, lambda: self.progress.set(0))
        
        threading.Thread(target=generate_thread, daemon=True).start()
        
    def format_research_project(self, text):
        """Formatage amélioré du projet de recherche"""
        # Ajout d'en-tête avec timestamp
        timestamp = datetime.now().strftime("%d/%m/%Y à %H:%M")
        header = f"🔬 PROJET DE RECHERCHE GÉNÉRÉ\n{'='*50}\nGénéré le {timestamp}\n\n"
        
        # Amélioration de la mise en forme
        formatted = text.replace("**", "").replace("*", "•")
        
        # Ajout de séparateurs visuels
        formatted = formatted.replace("1. **", "\n" + "="*60 + "\n1. ")
        formatted = formatted.replace("2. **", "\n" + "="*60 + "\n2. ")
        formatted = formatted.replace("3. **", "\n" + "="*60 + "\n3. ")
        formatted = formatted.replace("4. **", "\n" + "="*60 + "\n4. ")
        formatted = formatted.replace("5. **", "\n" + "="*60 + "\n5. ")
        formatted = formatted.replace("6. **", "\n" + "="*60 + "\n6. ")
        formatted = formatted.replace("7. **", "\n" + "="*60 + "\n7. ")
        formatted = formatted.replace("8. **", "\n" + "="*60 + "\n8. ")
        formatted = formatted.replace("9. **", "\n" + "="*60 + "\n9. ")
        
        return header + formatted
        
    def display_result(self, result):
        """Affichage du résultat généré"""
        self.result_text.delete("1.0", tk.END)
        self.result_text.insert("1.0", result)
        
    def reset_generate_button(self):
        """Réinitialisation du bouton de génération"""
        self.is_generating = False
        self.generate_btn.configure(text="🚀 Générer le Projet", state="normal")
        
    def clear_input(self):
        """Effacement du champ de saisie"""
        self.job_text.delete("1.0", tk.END)
        self.job_text.insert("1.0", "Collez ici l'offre d'emploi de recherche...")
        
    def copy_result(self):
        """Copie du résultat dans le presse-papier"""
        result = self.result_text.get("1.0", tk.END)
        self.root.clipboard_clear()
        self.root.clipboard_append(result)
        self.update_status("📋 Résultat copié dans le presse-papier")
        messagebox.showinfo("Succès", "Projet copié dans le presse-papier !")
        
    def save_result(self):
        """Sauvegarde du résultat dans un fichier"""
        result = self.result_text.get("1.0", tk.END)
        if not result.strip():
            messagebox.showwarning("Attention", "Aucun projet à sauvegarder")
            return
            
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"projet_recherche_{timestamp}.txt"
        
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(result)
            self.update_status(f"💾 Projet sauvegardé: {filename}")
            messagebox.showinfo("Succès", f"Projet sauvegardé dans:\n{filename}")
        except Exception as e:
            messagebox.showerror("Erreur", f"Erreur lors de la sauvegarde:\n{str(e)}")
            
    def update_status(self, message):
        """Mise à jour de la barre de statut"""
        self.status_label.configure(text=message)
        
    def run(self):
        """Lancement de l'application"""
        # Configuration de la fermeture
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        
        # Démarrage de l'interface
        self.root.mainloop()
        
    def on_closing(self):
        """Gestion de la fermeture de l'application"""
        if self.is_generating:
            if messagebox.askokcancel("Fermeture", "Une génération est en cours. Voulez-vous vraiment fermer ?"):
                self.root.destroy()
        else:
            self.root.destroy()

# Point d'entrée de l'application
if __name__ == "__main__":
    try:
        app = ResearchProjectApp()
        app.run()
    except ImportError as e:
        print("Erreur: Modules requis manquants")
        print("Installez les dépendances avec:")
        print("pip install customtkinter requests")
        print(f"Détail de l'erreur: {e}")
    except Exception as e:
        print(f"Erreur lors du lancement de l'application: {e}")