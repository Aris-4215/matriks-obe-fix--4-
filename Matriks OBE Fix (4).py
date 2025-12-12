import customtkinter as ctk
from tkinter import messagebox

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")

class OBEManualApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Matriks Metode Operasi Baris Elementer (OBE)")
        self.geometry("900x900")
        self.resizable(True, True)
        
        #Variabel untuk menyimpan hasil hitungan substitusi
        self.nilai_z = None
        self.nilai_y = None
        self.nilai_x = None

        #Agar kalau layar penuh bisa discroll
        self.scroll_frame = ctk.CTkScrollableFrame(self, fg_color="transparent")
        self.scroll_frame.pack(fill="both", expand=True, padx=10, pady=10)

        #BAGIAN 1: SOAL
        self.frame_soal = ctk.CTkFrame(self.scroll_frame, fg_color="#2b2b2b")
        self.frame_soal.pack(pady=10, padx=20, fill="x")

        ctk.CTkLabel(self.frame_soal, text="SOAL:", font=("Arial", 12, "bold"), text_color="gray").pack()
        label_soal = (
            "1)  x1 +  x2 +  x3 =  8\n"
            "2)  x1 + 2x2 + 2x3 = 14\n"
            "3) 2x1 +  x2 + 2x3 = 13"
        )
        ctk.CTkLabel(self.frame_soal, text=label_soal, font=("Consolas", 14), text_color="white").pack(pady=5)

        #BAGIAN 2: MATRIKS OBE
        ctk.CTkLabel(self.scroll_frame, text="TAHAP 1: OPERASI BARIS ELEMENTER (OBE)", font=("Arial", 18, "bold"), text_color="#3B8ED0").pack(pady=(10, 5))
        
        self.frame_matriks = ctk.CTkFrame(self.scroll_frame, fg_color="#2b2b2b", corner_radius=15)
        self.frame_matriks.pack(pady=10)

        self.entries = [] 
        for r in range(3):
            row_frame = ctk.CTkFrame(self.frame_matriks, fg_color="transparent")
            row_frame.pack(pady=5, padx=10)
            ctk.CTkLabel(row_frame, text=f"B{r+1}", font=("Arial", 14, "bold"), text_color="#F5A623", width=30).pack(side="left")
            row_entries = []
            for c in range(4):
                def_val = ""
                if r==0: def_val = ["0", "0", "0", "0"][c]
                if r==1: def_val = ["0", "0", "0", "0"][c]
                if r==2: def_val = ["0", "0", "0", "0"][c]
                
                entry = ctk.CTkEntry(row_frame, width=70, font=("Consolas", 18, "bold"), justify="center")
                entry.insert(0, def_val)
                entry.pack(side="left", padx=5)
                if c == 2: ctk.CTkLabel(row_frame, text="|", font=("Arial", 24)).pack(side="left", padx=5)
                row_entries.append(entry)
            self.entries.append(row_entries)

        #Panel Operasi OBE
        self.frame_operasi = ctk.CTkFrame(self.scroll_frame, fg_color="#1a1a1a", border_width=1, border_color="#555")
        self.frame_operasi.pack(pady=10)
        
        #Pilihan Baris Target
        ctk.CTkLabel(self.frame_operasi, text="Ubah Baris:", font=("Arial", 12)).pack(side="left", padx=5)
        self.cb_target = ctk.CTkComboBox(self.frame_operasi, values=["B1", "B2", "B3"], width=70, font=("Arial", 14, "bold"), state="readonly")
        self.cb_target.set("B2")
        self.cb_target.pack(side="left", padx=5)

        #Label "="
        ctk.CTkLabel(self.frame_operasi, text="=", font=("Arial", 20, "bold")).pack(side="left", padx=10)
        
        #Label Baris Target (Static)
        self.lbl_target_static = ctk.CTkLabel(self.frame_operasi, text="B2", font=("Arial", 14, "bold"), text_color="white")
        self.lbl_target_static.pack(side="left", padx=5)
        
        #Event agar label static berubah sesuai combo box
        self.cb_target.configure(command=lambda x: self.lbl_target_static.configure(text=x))
        
        self.cb_op = ctk.CTkComboBox(self.frame_operasi, values=["-", "+"], width=60)
        self.cb_op.set("-")
        self.cb_op.pack(side="left", padx=5)
        
        ctk.CTkLabel(self.frame_operasi, text="(").pack(side="left")
        self.ent_scalar = ctk.CTkEntry(self.frame_operasi, width=50)
        self.ent_scalar.insert(0, "1")
        self.ent_scalar.pack(side="left")
        ctk.CTkLabel(self.frame_operasi, text="*").pack(side="left")
        self.cb_source = ctk.CTkComboBox(self.frame_operasi, values=["B1", "B2", "B3"], width=60)
        self.cb_source.set("B1")
        self.cb_source.pack(side="left", padx=5)
        ctk.CTkLabel(self.frame_operasi, text=")").pack(side="left")
        
        ctk.CTkButton(self.frame_operasi, text="HITUNG OBE", width=100, fg_color="green", command=self.lakukan_obe).pack(side="left", padx=10, pady=5)

        #BAGIAN 3: SUBSTITUSI BALIK
        ctk.CTkLabel(self.scroll_frame, text="TAHAP 2: SUBSTITUSI BALIK", font=("Arial", 18, "bold"), text_color="#F5A623").pack(pady=(30, 5))
        ctk.CTkLabel(self.scroll_frame, text="Lihat hasil matriks di atas, lalu masukkan angkanya ke kolom di bawah ini:", font=("Arial", 12)).pack()

        #FRAME Z
        self.frame_z = ctk.CTkFrame(self.scroll_frame, fg_color="#222", border_width=1, border_color="gray")
        self.frame_z.pack(pady=10, fill="x", padx=20)
        
        ctk.CTkLabel(self.frame_z, text="1. Mencari Nilai Z (Dari Baris 3)", font=("Arial", 12, "bold")).pack(anchor="w", padx=10, pady=5)
        frm_in_z = ctk.CTkFrame(self.frame_z, fg_color="transparent")
        frm_in_z.pack(pady=5)
        
        self.in_z_coef = ctk.CTkEntry(frm_in_z, width=60, placeholder_text="Koef")
        self.in_z_coef.pack(side="left", padx=5)
        ctk.CTkLabel(frm_in_z, text="z  =").pack(side="left", padx=5)
        self.in_z_res = ctk.CTkEntry(frm_in_z, width=60, placeholder_text="Hasil")
        self.in_z_res.pack(side="left", padx=5)
        ctk.CTkButton(frm_in_z, text="Hitung Z", width=80, command=self.hitung_z).pack(side="left", padx=20)
        self.lbl_res_z = ctk.CTkLabel(frm_in_z, text="Z = ...", font=("Arial", 16, "bold"), text_color="#F5A623")
        self.lbl_res_z.pack(side="left", padx=20)

        #FRAME Y
        self.frame_y = ctk.CTkFrame(self.scroll_frame, fg_color="#222", border_width=1, border_color="gray")
        self.frame_y.pack(pady=10, fill="x", padx=20)
        
        ctk.CTkLabel(self.frame_y, text="2. Mencari Nilai Y (Dari Baris 2)", font=("Arial", 12, "bold")).pack(anchor="w", padx=10, pady=5)
        frm_in_y = ctk.CTkFrame(self.frame_y, fg_color="transparent")
        frm_in_y.pack(pady=5)
        
        self.in_y_coef = ctk.CTkEntry(frm_in_y, width=60, placeholder_text="Koef Y")
        self.in_y_coef.pack(side="left", padx=5)
        ctk.CTkLabel(frm_in_y, text="y  +").pack(side="left")
        self.in_y_z_coef = ctk.CTkEntry(frm_in_y, width=60, placeholder_text="Koef Z")
        self.in_y_z_coef.pack(side="left", padx=5)
        self.lbl_y_z_val = ctk.CTkLabel(frm_in_y, text="(Z=?)", text_color="gray") 
        self.lbl_y_z_val.pack(side="left")
        ctk.CTkLabel(frm_in_y, text=" =").pack(side="left", padx=5)
        self.in_y_res = ctk.CTkEntry(frm_in_y, width=60, placeholder_text="Hasil")
        self.in_y_res.pack(side="left", padx=5)
        ctk.CTkButton(frm_in_y, text="Hitung Y", width=80, command=self.hitung_y).pack(side="left", padx=20)
        self.lbl_res_y = ctk.CTkLabel(frm_in_y, text="Y = ...", font=("Arial", 16, "bold"), text_color="#F5A623")
        self.lbl_res_y.pack(side="left", padx=20)

        #FRAME X
        self.frame_x = ctk.CTkFrame(self.scroll_frame, fg_color="#222", border_width=1, border_color="gray")
        self.frame_x.pack(pady=10, fill="x", padx=20)
        
        ctk.CTkLabel(self.frame_x, text="3. Mencari Nilai X (Dari Baris 1)", font=("Arial", 12, "bold")).pack(anchor="w", padx=10, pady=5)
        frm_in_x = ctk.CTkFrame(self.frame_x, fg_color="transparent")
        frm_in_x.pack(pady=5)
        
        self.in_x_coef = ctk.CTkEntry(frm_in_x, width=50, placeholder_text="Koef X")
        self.in_x_coef.pack(side="left", padx=2)
        ctk.CTkLabel(frm_in_x, text="x +").pack(side="left")
        self.in_x_y_coef = ctk.CTkEntry(frm_in_x, width=50, placeholder_text="Koef Y")
        self.in_x_y_coef.pack(side="left", padx=2)
        self.lbl_x_y_val = ctk.CTkLabel(frm_in_x, text="(Y=?)", text_color="gray")
        self.lbl_x_y_val.pack(side="left")
        ctk.CTkLabel(frm_in_x, text="+").pack(side="left")
        self.in_x_z_coef = ctk.CTkEntry(frm_in_x, width=50, placeholder_text="Koef Z")
        self.in_x_z_coef.pack(side="left", padx=2)
        self.lbl_x_z_val = ctk.CTkLabel(frm_in_x, text="(Z=?)", text_color="gray")
        self.lbl_x_z_val.pack(side="left")
        ctk.CTkLabel(frm_in_x, text="=").pack(side="left", padx=2)
        self.in_x_res = ctk.CTkEntry(frm_in_x, width=50, placeholder_text="Hasil")
        self.in_x_res.pack(side="left", padx=2)
        ctk.CTkButton(frm_in_x, text="Hitung X", width=80, command=self.hitung_x).pack(side="left", padx=10)
        self.lbl_res_x = ctk.CTkLabel(frm_in_x, text="X = ...", font=("Arial", 16, "bold"), text_color="#F5A623")
        self.lbl_res_x.pack(side="left", padx=10)


    #LOGIKA OBE
    def get_matrix(self):
        m = []
        try:
            for r in range(3):
                row = []
                for c in range(4):
                    row.append(float(self.entries[r][c].get()))
                m.append(row)
            return m
        except: return None

    def set_matrix(self, m):
        for r in range(3):
            for c in range(4):
                val = m[r][c]
                txt = f"{val:.0f}" if val.is_integer() else f"{val:.2f}"
                self.entries[r][c].delete(0, "end")
                self.entries[r][c].insert(0, txt)

    def lakukan_obe(self):
        m = self.get_matrix()
        if not m: return
        try:
            tIdx = int(self.cb_target.get()[1])-1
            sIdx = int(self.cb_source.get()[1])-1
            op = self.cb_op.get()
            scalar = float(self.ent_scalar.get())
            
            for c in range(4):
                vS = m[sIdx][c]
                vT = m[tIdx][c]
                if op == "+": m[tIdx][c] = vT + (scalar * vS)
                else: m[tIdx][c] = vT - (scalar * vS)
            self.set_matrix(m)
        except: messagebox.showerror("Error", "Input salah")

    #LOGIKA SUBSTITUSI
    def hitung_z(self):
        try:
            coef = float(self.in_z_coef.get())
            res = float(self.in_z_res.get())
            self.nilai_z = res / coef
            
            #Tampilkan Hasil
            txt_z = f"{self.nilai_z:.0f}" if self.nilai_z.is_integer() else f"{self.nilai_z:.2f}"
            self.lbl_res_z.configure(text=f"Z = {txt_z}")
            
            #Update informasi di baris Y dan X
            self.lbl_y_z_val.configure(text=f"({txt_z})")
            self.lbl_x_z_val.configure(text=f"({txt_z})")
        except:
            messagebox.showerror("Error", "Masukkan angka koefisien dan hasil dari Baris 3!")

    def hitung_y(self):
        if self.nilai_z is None:
            messagebox.showwarning("Urutan Salah", "Hitung nilai Z terlebih dahulu!")
            return
        try:
            coef_y = float(self.in_y_coef.get())
            coef_z = float(self.in_y_z_coef.get())
            res = float(self.in_y_res.get())
            
            #Rumus: coef_y * Y + coef_z * Z = res
            #Y = (res - (coef_z * Z)) / coef_y
            
            self.nilai_y = (res - (coef_z * self.nilai_z)) / coef_y
            
            txt_y = f"{self.nilai_y:.0f}" if self.nilai_y.is_integer() else f"{self.nilai_y:.2f}"
            self.lbl_res_y.configure(text=f"Y = {txt_y}")
            
            #Update informasi di baris X
            self.lbl_x_y_val.configure(text=f"({txt_y})")
        except:
            messagebox.showerror("Error", "Masukkan angka koefisien dan hasil dari Baris 2!")

    def hitung_x(self):
        if self.nilai_y is None or self.nilai_z is None:
            messagebox.showwarning("Urutan Salah", "Hitung nilai Z dan Y terlebih dahulu!")
            return
        try:
            coef_x = float(self.in_x_coef.get())
            coef_y = float(self.in_x_y_coef.get())
            coef_z = float(self.in_x_z_coef.get())
            res = float(self.in_x_res.get())
            
            #Rumus: coef_x * X + coef_y * Y + coef_z * Z = res
            #X = (res - (coef_y * Y) - (coef_z * Z)) / coef_x
            
            self.nilai_x = (res - (coef_y * self.nilai_y) - (coef_z * self.nilai_z)) / coef_x
            
            txt_x = f"{self.nilai_x:.0f}" if self.nilai_x.is_integer() else f"{self.nilai_x:.2f}"
            self.lbl_res_x.configure(text=f"X = {txt_x}")
        except:
            messagebox.showerror("Error", "Masukkan angka koefisien dan hasil dari Baris 1!")

if __name__ == "__main__":
    app = OBEManualApp()
    app.mainloop()