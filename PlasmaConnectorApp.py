import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import time
import threading

class PlasmaConnectorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("PlasmaConnect - Instant Donor Connector")
        self.root.geometry("1100x650")
        self.root.configure(bg="#f4f6f9")

        self.donor_db = [
            {"id": "D-1001", "name": "Rahul K.", "blood": "B-", "location": "Delhi", "status": "Available"},
            {"id": "D-1002", "name": "Priya M.", "blood": "O+", "location": "Mumbai", "status": "Available"},
            {"id": "D-1003", "name": "Amit S.", "blood": "A-", "location": "Delhi", "status": "Cooldown"},
            {"id": "D-1004", "name": "Sarah J.", "blood": "B-", "location": "Noida", "status": "Available"},
            {"id": "D-1005", "name": "Vikram R.", "blood": "AB+", "location": "Gurgaon", "status": "Available"}
        ]
        
        self.create_widgets()

    def create_widgets(self):
        header = tk.Frame(self.root, bg="#1e293b", height=60)
        header.pack(fill=tk.X)
        tk.Label(header, text="PlasmaConnect", font=("Segoe UI", 18, "bold"), fg="#38bdf8", bg="#1e293b").pack(side=tk.LEFT, padx=20, pady=10)
        tk.Label(header, text="Instant Blood Product Matching Engine", font=("Segoe UI", 10), fg="#94a3b8", bg="#1e293b").pack(side=tk.LEFT, padx=10, pady=10)

        main_frame = tk.Frame(self.root, bg="#f4f6f9", padx=20, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True)

        left_frame = tk.Frame(main_frame, bg="#ffffff", relief=tk.RAISED, bd=1)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))

        tk.Label(left_frame, text="Patient & Emergency Request", font=("Segoe UI", 12, "bold"), bg="#ffffff", fg="#1e293b").pack(anchor=tk.W, padx=15, pady=10)

        form_frame = tk.Frame(left_frame, bg="#ffffff", padx=15, pady=10)
        form_frame.pack(fill=tk.X)

        tk.Label(form_frame, text="Patient Name:", bg="#ffffff").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.entry_name = tk.Entry(form_frame, width=30)
        self.entry_name.grid(row=0, column=1, pady=5, sticky=tk.W)

        tk.Label(form_frame, text="Required Blood Type:", bg="#ffffff").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.combo_blood = ttk.Combobox(form_frame, values=["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"], state="readonly", width=28)
        self.combo_blood.set("Select Type")
        self.combo_blood.grid(row=1, column=1, pady=5, sticky=tk.W)

        tk.Label(form_frame, text="Units Required:", bg="#ffffff").grid(row=2, column=0, sticky=tk.W, pady=5)
        self.entry_units = tk.Entry(form_frame, width=30)
        self.entry_units.insert(0, "2")
        self.entry_units.grid(row=2, column=1, pady=5, sticky=tk.W)

        tk.Label(form_frame, text="Hospital Location:", bg="#ffffff").grid(row=3, column=0, sticky=tk.W, pady=5)
        self.entry_loc = tk.Entry(form_frame, width=30)
        self.entry_loc.insert(0, "Central Hospital, Ward 4")
        self.entry_loc.grid(row=3, column=1, pady=5, sticky=tk.W)

        btn_frame = tk.Frame(left_frame, bg="#ffffff", padx=15, pady=15)
        btn_frame.pack(fill=tk.X)
        
        self.btn_search = tk.Button(btn_frame, text="🔍 Instant Match Donors", bg="#38bdf8", fg="white", font=("Segoe UI", 11, "bold"), padx=20, pady=8, command=self.start_match_process)
        self.btn_search.pack(side=tk.LEFT)

        right_frame = tk.Frame(main_frame, bg="#ffffff", relief=tk.RAISED, bd=1)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        tk.Label(right_frame, text="Donor Database & API Log", font=("Segoe UI", 12, "bold"), bg="#ffffff", fg="#1e293b").pack(anchor=tk.W, padx=15, pady=10)

        self.tree = ttk.Treeview(right_frame, columns=("ID", "Name", "Blood", "Location", "Status"), show="headings", height=8)
        self.tree.heading("ID", text="ID")
        self.tree.heading("Name", text="Name")
        self.tree.heading("Blood", text="Blood Type")
        self.tree.heading("Location", text="Location")
        self.tree.heading("Status", text="Status")
        self.tree.pack(fill=tk.X, padx=15, pady=5)

        for donor in self.donor_db:
            color = "#10b981" if donor['status'] == "Available" else "#ef4444"
            self.tree.insert("", tk.END, values=(donor['id'], donor['name'], donor['blood'], donor['location'], donor['status']), tags=(color,))
        
        self.tree.tag_configure("#10b981", foreground="#10b981")
        self.tree.tag_configure("#ef4444", foreground="#ef4444")

        tk.Label(right_frame, text="API Matching Console Log:", bg="#ffffff", font=("Segoe UI", 10)).pack(anchor=tk.W, padx=15, pady=(15, 5))
        
        self.log_area = scrolledtext.ScrolledText(right_frame, height=15, bg="#1e293b", fg="#a5f3fc", font=("Consolas", 10), state=tk.DISABLED)
        self.log_area.pack(fill=tk.BOTH, expand=True, padx=15, pady=(0, 15))

        self.log_message(">> System Ready. Plasma Database Connected.")
        self.log_message(">> Waiting for emergency matching request...")

    def log_message(self, msg):
        self.log_area.config(state=tk.NORMAL)
        self.log_area.insert(tk.END, msg + "\n")
        self.log_area.see(tk.END)
        self.log_area.config(state=tk.DISABLED)

    def start_match_process(self):
        p_name = self.entry_name.get().strip()
        b_type = self.combo_blood.get()
        units = self.entry_units.get().strip()
        loc = self.entry_loc.get().strip()

        if not p_name or b_type == "Select Type" or not units or not loc:
            messagebox.showerror("Error", "Please fill all patient details correctly!")
            return

        self.btn_search.config(state=tk.DISABLED, text="Processing...")
        self.log_message("="*40)
        self.log_message(f">> INITIATING EMERGENCY MATCHING REQUEST...")
        self.log_message(f">> Patient: {p_name}")
        self.log_message(f">> Required: {b_type} ({units} Units)")
        
        threading.Thread(target=self.run_matching_simulation, args=(p_name, b_type, units, loc), daemon=True).start()

    def run_matching_simulation(self, p_name, b_type, units, loc):
        try:
            time.sleep(1.5)
            self.log_message(">> Sending request to Matching Engine API v3.2...")
            time.sleep(1)
            
            api_request = {
                "patient_id": f"EM-{int(time.time())}",
                "blood_req": b_type,
                "units": units
            }
            
            self.log_message(f">> API Request Payload: {api_request}")
            time.sleep(1.5)
            self.log_message(">> Matching Engine processing donor genetics...")
            time.sleep(2)

            matched_donors = []
            for donor in self.donor_db:
                if donor['blood'] == b_type and donor['status'] == "Available":
                    matched_donors.append(donor)

            self.log_message(f">> API Response: {len(matched_donors)} compatible donors found in database.")
            
            if matched_donors:
                self.log_message(">> SUCCESS: Perfect Blood Match Located!")
                for donor in matched_donors:
                    self.log_message(f"   -> Donor: {donor['name']} (ID: {donor['id']}) | Location: {donor['location']}")
                    time.sleep(0.5)
                
                nearest = matched_donors[0]
                self.log_message(">> DISPATCHING ALERT TO DONORS...")
                time.sleep(1.5)
                self.log_message(">> Donor Accept. Arrival ETA: 15 minutes.")
                self.log_message(f">> CONFIRMATION CODE: {int(time.time()) % 10000}-A9")
                
                self.root.after(0, lambda: messagebox.showinfo("Match Found", f"Donor {nearest['name']} matched successfully!\nETA: 15 min."))
            else:
                self.log_message(">> ALERT: No matching donors found in active database.")
                self.log_message(">> SENDING REQUEST TO CITY-WIDE NETWORK API...")
                time.sleep(1.5)
                self.log_message(">> External API Response: Potential match found at 25km distance.")
                self.root.after(0, lambda: messagebox.showwarning("Partial Match", "No immediate local match.\nExternal donor found at 25km."))

        except Exception as e:
            self.log_message(f">> CRITICAL ERROR: {str(e)}")
        finally:
            self.root.after(0, lambda: self.btn_search.config(state=tk.NORMAL, text="🔍 Instant Match Donors"))

if __name__ == "__main__":
    root = tk.Tk()
    app = PlasmaConnectorApp(root)
    root.mainloop()
