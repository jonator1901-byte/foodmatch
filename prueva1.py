import tkinter as tk
from tkinter import font
import urllib.request
import threading
import io
import random

try:
    from PIL import Image, ImageTk
    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False

# ── datos ──────────────────────────────────────────────────────────────────────
FOODS = [
    {"name": "Pizza Margherita",        "emoji": "🍕", "origin": "Italia",        "desc": "Masa napolitana con tomate, mozzarella y albahaca.",         "tags": ["salado","reconfortante"], "img": "https://images.pexels.com/photos/2147491/pexels-photo-2147491.jpeg?w=400"},
    {"name": "Tacos al pastor",          "emoji": "🌮", "origin": "Mexico",        "desc": "Cerdo en achiote con piña, cilantro y cebolla.",              "tags": ["picante","salado"],       "img": "https://images.pexels.com/photos/2092507/pexels-photo-2092507.jpeg?w=400"},
    {"name": "Ramen tonkotsu",           "emoji": "🍜", "origin": "Japon",         "desc": "Caldo cremoso de cerdo con chashu y huevo marinado.",         "tags": ["salado","rico"],          "img": "https://images.pexels.com/photos/1731535/pexels-photo-1731535.jpeg?w=400"},
    {"name": "Croissant mantequilla",    "emoji": "🥐", "origin": "Francia",       "desc": "Hojaldre dorado y crujiente con mantequilla francesa.",       "tags": ["dulce","crujiente"],      "img": "https://images.pexels.com/photos/3892469/pexels-photo-3892469.jpeg?w=400"},
    {"name": "Bibimbap",                 "emoji": "🍚", "origin": "Corea",         "desc": "Arroz con vegetales, carne y salsa gochujang.",               "tags": ["picante","salado"],       "img": "https://images.pexels.com/photos/4518658/pexels-photo-4518658.jpeg?w=400"},
    {"name": "Pad Thai",                 "emoji": "🍝", "origin": "Tailandia",     "desc": "Fideos de arroz con camaron, cacahuate y lima.",              "tags": ["salado","dulce"],         "img": "https://images.pexels.com/photos/1640777/pexels-photo-1640777.jpeg?w=400"},
    {"name": "Arepa con queso",          "emoji": "🫓", "origin": "Colombia",      "desc": "Masa de maiz tostada rellena de queso blanco.",               "tags": ["salado","reconfortante"], "img": "https://images.pexels.com/photos/6605201/pexels-photo-6605201.jpeg?w=400"},
    {"name": "Ceviche peruano",          "emoji": "🐟", "origin": "Peru",          "desc": "Pescado en limon con aji amarillo y cebolla morada.",         "tags": ["picante","fresco"],       "img": "https://images.pexels.com/photos/8448323/pexels-photo-8448323.jpeg?w=400"},
    {"name": "Tiramisu",                 "emoji": "🍮", "origin": "Italia",        "desc": "Mascarpone con cafe expresso y cacao en polvo.",              "tags": ["dulce","rico"],           "img": "https://images.pexels.com/photos/6880219/pexels-photo-6880219.jpeg?w=400"},
    {"name": "Falafel wrap",             "emoji": "🥙", "origin": "Medio Oriente", "desc": "Garbanzo frito con tahini, pepino y tomate.",                 "tags": ["salado","fresco"],        "img": "https://images.pexels.com/photos/1211887/pexels-photo-1211887.jpeg?w=400"},
    {"name": "Burger doble",             "emoji": "🍔", "origin": "EE.UU.",        "desc": "Doble carne aplastada, cheddar y salsa especial.",            "tags": ["salado","crujiente"],     "img": "https://images.pexels.com/photos/1639557/pexels-photo-1639557.jpeg?w=400"},
    {"name": "Sushi rolls",              "emoji": "🍣", "origin": "Japon",         "desc": "Rolls de salmon y aguacate con soja y wasabi.",               "tags": ["fresco","salado"],        "img": "https://images.pexels.com/photos/357756/pexels-photo-357756.jpeg?w=400"},
    {"name": "Paella valenciana",        "emoji": "🥘", "origin": "Espana",        "desc": "Arroz con azafran, conejo, pollo y judias verdes.",           "tags": ["salado","rico"],          "img": "https://images.pexels.com/photos/12419141/pexels-photo-12419141.jpeg?w=400"},
    {"name": "Pancakes con maple",       "emoji": "🥞", "origin": "EE.UU.",        "desc": "Tortitas esponjosas con jarabe de arce y mantequilla.",       "tags": ["dulce","reconfortante"],  "img": "https://images.pexels.com/photos/376464/pexels-photo-376464.jpeg?w=400"},
    {"name": "Empanadas de carne",       "emoji": "🥟", "origin": "Argentina",     "desc": "Masa crocante rellena de carne, aceituna y huevo.",           "tags": ["salado","crujiente"],     "img": "https://images.pexels.com/photos/6605298/pexels-photo-6605298.jpeg?w=400"},
    {"name": "Tom Yum Goong",            "emoji": "🍲", "origin": "Tailandia",     "desc": "Sopa picante con camarones y lemongrass.",                    "tags": ["picante","fresco"],       "img": "https://images.pexels.com/photos/699953/pexels-photo-699953.jpeg?w=400"},
    {"name": "Churros con chocolate",    "emoji": "🍩", "origin": "Espana",        "desc": "Masa frita con azucar y chocolate caliente.",                 "tags": ["dulce","crujiente"],      "img": "https://images.pexels.com/photos/6941027/pexels-photo-6941027.jpeg?w=400"},
    {"name": "Pho bo",                   "emoji": "🍵", "origin": "Vietnam",       "desc": "Caldo de res con fideos de arroz y hierbas frescas.",         "tags": ["salado","fresco"],        "img": "https://images.pexels.com/photos/4048802/pexels-photo-4048802.jpeg?w=400"},
    {"name": "Mole negro con pollo",     "emoji": "🍗", "origin": "Mexico",        "desc": "Salsa de chile mulato y cacao sobre pollo tierno.",           "tags": ["picante","rico"],         "img": "https://images.pexels.com/photos/2673353/pexels-photo-2673353.jpeg?w=400"},
    {"name": "Cheesecake frutos rojos",  "emoji": "🍰", "origin": "EE.UU.",        "desc": "Crema de queso suave con coulis de fresas y arandanos.",      "tags": ["dulce","rico"],           "img": "https://images.pexels.com/photos/1126359/pexels-photo-1126359.jpeg?w=400"},
]

TAG_COLORS = {
    "picante":       ("#FAEEE6", "#8B3010"),
    "dulce":         ("#FDF0F5", "#8B2050"),
    "salado":        ("#EDF3F8", "#1A4870"),
    "fresco":        ("#E1F5EE", "#075040"),
    "reconfortante": ("#F5EFF8", "#5A2A7A"),
    "crujiente":     ("#FAEEDA", "#7A4A08"),
    "rico":          ("#F1EFE8", "#3A3830"),
}

# ── app ────────────────────────────────────────────────────────────────────────
class FoodSwipe:
    W, H = 480, 720

    def __init__(self):
        self.root = tk.Tk()
        self.root.title("FoodSwipe")
        self.root.geometry(f"{self.W}x{self.H}")
        self.root.resizable(False, False)
        self.root.configure(bg="#F7F3EE")

        self.deck = random.sample(FOODS, len(FOODS))
        self.idx = 0
        self.liked = []
        self.noped = 0
        self._photo_cache = {}
        self._drag_x = 0
        self._drag_start = 0

        self._build_ui()
        self._show_card()

    # ── UI construction ────────────────────────────────────────────────────────
    def _build_ui(self):
        # header
        hdr = tk.Frame(self.root, bg="#F7F3EE")
        hdr.pack(pady=(18, 4))
        tk.Label(hdr, text="FoodSwipe", font=("Georgia", 22, "bold"),
                 bg="#F7F3EE", fg="#1a1a1a").pack()
        tk.Label(hdr, text="desliza con el mouse o usa los botones",
                 font=("Arial", 10), bg="#F7F3EE", fg="#aaaaaa").pack()

        # stats
        sf = tk.Frame(self.root, bg="#F7F3EE")
        sf.pack(pady=(6, 0))
        self._lbl_like = self._stat(sf, "0", "me gusta", "#E85D4A")
        self._lbl_nope = self._stat(sf, "0", "paso", "#4A86C8")
        self._lbl_rem  = self._stat(sf, str(len(self.deck)), "restantes", "#888888")

        # progress
        pf = tk.Frame(self.root, bg="#F7F3EE")
        pf.pack(fill="x", padx=40, pady=(8, 0))
        self._prog_canvas = tk.Canvas(pf, height=4, bg="#e0dbd2",
                                      highlightthickness=0)
        self._prog_canvas.pack(fill="x")
        self._prog_bar = self._prog_canvas.create_rectangle(
            0, 0, 0, 4, fill="#E85D4A", outline="")
        self._prog_lbl = tk.Label(pf, text="0 / " + str(len(self.deck)),
                                  font=("Arial", 9), bg="#F7F3EE", fg="#bbbbbb",
                                  anchor="e")
        self._prog_lbl.pack(fill="x")

        # card frame
        self._card_outer = tk.Frame(self.root, bg="#F7F3EE")
        self._card_outer.pack(pady=10)
        self._card_frame = tk.Frame(self._card_outer, width=320, height=420,
                                    bg="#ffffff",
                                    highlightbackground="#dddddd",
                                    highlightthickness=1,
                                    bd=0)
        self._card_frame.pack_propagate(False)
        self._card_frame.pack()

        # buttons
        bf = tk.Frame(self.root, bg="#F7F3EE")
        bf.pack(pady=8)
        self._btn_nope  = self._btn(bf, "✕ Paso",      "#4A86C8", "#EDF3F8", self._nope)
        self._btn_super = self._btn(bf, "★ Super",      "#B07010", "#FAEEDA", self._super_like, small=True)
        self._btn_like  = self._btn(bf, "♥ Me gusta",  "#E85D4A", "#FDF0F5", self._like)

        # drag bindings
        self._card_frame.bind("<ButtonPress-1>",   self._on_press)
        self._card_frame.bind("<B1-Motion>",        self._on_drag)
        self._card_frame.bind("<ButtonRelease-1>",  self._on_release)

        # done screen (hidden initially)
        self._done_frame = tk.Frame(self.root, bg="#F7F3EE")

    def _stat(self, parent, num, label, color):
        f = tk.Frame(parent, bg="#ffffff", highlightbackground="#e0dbd2",
                     highlightthickness=1, padx=14, pady=6)
        f.pack(side="left", padx=5)
        n = tk.Label(f, text=num, font=("Arial", 16, "bold"),
                     bg="#ffffff", fg="#1a1a1a")
        n.pack()
        tk.Label(f, text=label, font=("Arial", 9),
                 bg="#ffffff", fg=color).pack()
        return n

    def _btn(self, parent, text, fg, bg, cmd, small=False):
        size = 9 if small else 11
        b = tk.Button(parent, text=text, font=("Arial", size, "bold"),
                      fg=fg, bg=bg, activebackground=bg, activeforeground=fg,
                      relief="flat", bd=0, padx=16, pady=10,
                      cursor="hand2", command=cmd)
        b.pack(side="left", padx=6)
        return b

    # ── card rendering ─────────────────────────────────────────────────────────
    def _show_card(self):
        for w in self._card_frame.winfo_children():
            w.destroy()
        self._card_frame.configure(bg="#ffffff")

        if self.idx >= len(self.deck):
            self._show_done()
            return

        food = self.deck[self.idx]
        self._update_stats()

        # image area
        img_frame = tk.Frame(self._card_frame, width=320, height=200,
                             bg="#f0ebe3")
        img_frame.pack_propagate(False)
        img_frame.pack()

        self._img_label = tk.Label(img_frame, text=food["emoji"],
                                   font=("Arial", 72),
                                   bg="#f0ebe3", fg="#1a1a1a")
        self._img_label.pack(expand=True)

        # re-bind drag on image too
        img_frame.bind("<ButtonPress-1>",  self._on_press)
        img_frame.bind("<B1-Motion>",       self._on_drag)
        img_frame.bind("<ButtonRelease-1>", self._on_release)
        self._img_label.bind("<ButtonPress-1>",  self._on_press)
        self._img_label.bind("<B1-Motion>",       self._on_drag)
        self._img_label.bind("<ButtonRelease-1>", self._on_release)

        # load real image async
        if PIL_AVAILABLE:
            threading.Thread(target=self._load_image,
                             args=(food["img"], self._img_label, img_frame),
                             daemon=True).start()

        # stamp labels
        self._stamp_like = tk.Label(self._card_frame, text="ME GUSTA",
                                    font=("Georgia", 18, "bold"),
                                    fg="#E85D4A", bg="#ffffff",
                                    relief="solid", bd=3, padx=8, pady=3)
        self._stamp_nope = tk.Label(self._card_frame, text="PASO",
                                    font=("Georgia", 18, "bold"),
                                    fg="#4A86C8", bg="#ffffff",
                                    relief="solid", bd=3, padx=8, pady=3)

        # info
        info = tk.Frame(self._card_frame, bg="#ffffff", padx=16, pady=10)
        info.pack(fill="both", expand=True)

        tk.Label(info, text=food["name"], font=("Georgia", 16, "bold"),
                 bg="#ffffff", fg="#1a1a1a", anchor="w",
                 wraplength=280).pack(anchor="w")
        tk.Label(info, text="  " + food["origin"], font=("Arial", 10),
                 bg="#ffffff", fg="#aaaaaa", anchor="w").pack(anchor="w")
        tk.Label(info, text=food["desc"], font=("Arial", 11),
                 bg="#ffffff", fg="#666666", anchor="w",
                 wraplength=280, justify="left").pack(anchor="w", pady=(6, 8))

        # tags
        tf = tk.Frame(info, bg="#ffffff")
        tf.pack(anchor="w")
        for tag in food["tags"]:
            bg_c, fg_c = TAG_COLORS.get(tag, ("#eeeeee", "#333333"))
            tk.Label(tf, text=tag, font=("Arial", 9, "bold"),
                     bg=bg_c, fg=fg_c, padx=10, pady=3,
                     relief="flat").pack(side="left", padx=3)

    def _load_image(self, url, label, frame):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=6) as r:
                data = r.read()
            img = Image.open(io.BytesIO(data)).convert("RGB")
            img = img.resize((320, 200), Image.LANCZOS)
            photo = ImageTk.PhotoImage(img)
            self._photo_cache[url] = photo
            self.root.after(0, lambda: self._set_image(label, frame, photo))
        except Exception:
            pass

    def _set_image(self, label, frame, photo):
        try:
            label.configure(image=photo, text="", bg="#f0ebe3")
            label.image = photo
        except Exception:
            pass

    # ── drag ──────────────────────────────────────────────────────────────────
    def _on_press(self, e):
        self._drag_start = e.x_root
        self._drag_x = 0

    def _on_drag(self, e):
        self._drag_x = e.x_root - self._drag_start
        if self._drag_x > 40:
            self._stamp_like.place(x=160, y=20)
            self._stamp_nope.place_forget()
        elif self._drag_x < -40:
            self._stamp_nope.place(x=10, y=20)
            self._stamp_like.place_forget()
        else:
            self._stamp_like.place_forget()
            self._stamp_nope.place_forget()

    def _on_release(self, e):
        self._stamp_like.place_forget()
        self._stamp_nope.place_forget()
        if self._drag_x > 80:
            self._like()
        elif self._drag_x < -80:
            self._nope()
        self._drag_x = 0

    # ── swipe actions ──────────────────────────────────────────────────────────
    def _like(self):
        if self.idx < len(self.deck):
            self.liked.append(self.deck[self.idx])
            self.idx += 1
            self._show_card()

    def _nope(self):
        if self.idx < len(self.deck):
            self.noped += 1
            self.idx += 1
            self._show_card()

    def _super_like(self):
        if self.idx < len(self.deck):
            f = dict(self.deck[self.idx])
            f["super"] = True
            self.liked.append(f)
            self.idx += 1
            self._show_card()

    # ── stats ──────────────────────────────────────────────────────────────────
    def _update_stats(self):
        self._lbl_like.config(text=str(len(self.liked)))
        self._lbl_nope.config(text=str(self.noped))
        self._lbl_rem.config(text=str(max(0, len(self.deck) - self.idx)))
        total = len(self.deck)
        done = self.idx
        self._prog_canvas.update_idletasks()
        w = self._prog_canvas.winfo_width()
        fill_w = int(w * done / total) if total else 0
        self._prog_canvas.coords(self._prog_bar, 0, 0, fill_w, 4)
        self._prog_lbl.config(text=f"{done} / {total}")

    # ── best match ─────────────────────────────────────────────────────────────
    def _best_match(self):
        if not self.liked:
            return None
        scores = {}
        for f in self.liked:
            w = 3 if f.get("super") else 1
            for t in f["tags"]:
                scores[t] = scores.get(t, 0) + w
        liked_names = {f["name"] for f in self.liked}
        best, best_score = None, -1
        for f in FOODS:
            if f["name"] in liked_names:
                continue
            sc = sum(scores.get(t, 0) for t in f["tags"])
            if sc > best_score:
                best_score = sc
                best = f
        return best or self.liked[-1]

    # ── done screen ────────────────────────────────────────────────────────────
    def _show_done(self):
        self._card_outer.pack_forget()
        for w in self._done_frame.winfo_children():
            w.destroy()
        self._done_frame.pack(fill="both", expand=True, padx=30)

        tk.Label(self._done_frame, text="🎉", font=("Arial", 48),
                 bg="#F7F3EE").pack(pady=(10, 0))
        tk.Label(self._done_frame, text="Tu menu ideal",
                 font=("Georgia", 20, "bold"), bg="#F7F3EE",
                 fg="#1a1a1a").pack()
        tk.Label(self._done_frame, text="Basado en tus swipes",
                 font=("Arial", 11), bg="#F7F3EE", fg="#aaaaaa").pack(pady=(2, 12))

        match = self._best_match()
        if match:
            mf = tk.Frame(self._done_frame, bg="#ffffff",
                          highlightbackground="#e0dbd2", highlightthickness=1,
                          padx=16, pady=12)
            mf.pack(fill="x", pady=(0, 12))
            tk.Label(mf, text="MEJOR MATCH", font=("Arial", 9, "bold"),
                     bg="#ffffff", fg="#E85D4A").pack(anchor="w")
            row = tk.Frame(mf, bg="#ffffff")
            row.pack(anchor="w", pady=(6, 0))
            tk.Label(row, text=match["emoji"], font=("Arial", 36),
                     bg="#ffffff").pack(side="left", padx=(0, 12))
            info = tk.Frame(row, bg="#ffffff")
            info.pack(side="left")
            tk.Label(info, text=match["name"], font=("Georgia", 14, "bold"),
                     bg="#ffffff", fg="#1a1a1a").pack(anchor="w")
            tk.Label(info, text=match["origin"], font=("Arial", 10),
                     bg="#ffffff", fg="#aaaaaa").pack(anchor="w")
            tk.Label(info, text="Coincide con tus gustos!",
                     font=("Arial", 10, "italic"),
                     bg="#ffffff", fg="#666666").pack(anchor="w", pady=(4, 0))

        if self.liked:
            tk.Label(self._done_frame, text="Tus elecciones",
                     font=("Arial", 11, "bold"), bg="#F7F3EE",
                     fg="#1a1a1a").pack(anchor="w", pady=(4, 6))
            grid = tk.Frame(self._done_frame, bg="#F7F3EE")
            grid.pack(fill="x")
            for i, f in enumerate(self.liked):
                cell = tk.Frame(grid, bg="#ffffff",
                                highlightbackground="#e0dbd2",
                                highlightthickness=1,
                                width=90, height=70)
                cell.pack_propagate(False)
                cell.grid(row=i // 4, column=i % 4, padx=4, pady=4)
                star = " ⭐" if f.get("super") else ""
                tk.Label(cell, text=f["emoji"], font=("Arial", 22),
                         bg="#ffffff").pack(expand=True)
                tk.Label(cell, text=f["name"][:10] + star,
                         font=("Arial", 8), bg="#ffffff",
                         fg="#666666", wraplength=85).pack()

        tk.Button(self._done_frame, text="Jugar de nuevo",
                  font=("Arial", 12, "bold"),
                  bg="#1a1a1a", fg="#ffffff", activebackground="#333333",
                  activeforeground="#ffffff", relief="flat", bd=0,
                  padx=20, pady=10, cursor="hand2",
                  command=self._restart).pack(pady=16)

    def _restart(self):
        self.deck = random.sample(FOODS, len(FOODS))
        self.idx = 0
        self.liked = []
        self.noped = 0
        self._done_frame.pack_forget()
        self._card_outer.pack(pady=10)
        self._show_card()

    def run(self):
        self.root.mainloop()


# ── main ───────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    if not PIL_AVAILABLE:
        print("INFO: Para ver imagenes reales instala Pillow:")
        print("      pip install Pillow")
        print("      Sin Pillow la app funciona igual pero con emojis.\n")
    app = FoodSwipe()
    app.run()