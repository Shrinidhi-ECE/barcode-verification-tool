#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════════════╗
║       KAYNES ELECTRONICS — BARCODE VERIFICATION SYSTEM v3.1         ║
║     Developed by Shrinidhi S  |  Quality Assurance Executive         ║
╚══════════════════════════════════════════════════════════════════════╝
Requirements: PyQt5  →  pip install PyQt5
"""

import sys, os, re, json, base64, hashlib, datetime, shutil, subprocess, csv
import sqlite3, tempfile
from pathlib import Path

from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QDialog, QWidget, QVBoxLayout, QHBoxLayout,
    QGridLayout, QFormLayout, QLabel, QLineEdit, QComboBox, QPushButton,
    QTableWidget, QTableWidgetItem, QTabWidget, QFrame, QScrollArea,
    QFileDialog, QMessageBox, QGroupBox, QTextEdit, QHeaderView,
    QAbstractItemView, QSizePolicy, QSpacerItem, QToolBar, QAction,
    QStatusBar, QColorDialog, QListWidget, QListWidgetItem, QStackedWidget,
    QCheckBox, QDialogButtonBox, QProgressBar, QSplitter, QToolButton,
    QMenu, QMenuBar, QInputDialog, QStyle, QSpinBox
)
from PyQt5.QtCore import (
    Qt, QTimer, QSize, QDateTime, QSettings, QRect, QPoint, pyqtSignal,
    QThread, QObject
)
from PyQt5.QtGui import (
    QFont, QPixmap, QPainter, QColor, QBrush, QPen, QIcon,
    QLinearGradient, QPalette, QImage, QCursor, QFontMetrics, QKeySequence
)

# ══════════════════════════════════════════════════════════════════════════════
#  BRAND PALETTE
# ══════════════════════════════════════════════════════════════════════════════
C_RED       = "#8B1A1A"
C_RED_DARK  = "#5C1010"
C_RED_LITE  = "#B22222"
C_NAVY      = "#1C1C2E"
C_NAV_HOVER = "#2A2A45"
C_BG        = "#F0F2F5"
C_CARD      = "#FFFFFF"
C_BORDER    = "#D8DCE0"
C_TEXT      = "#2C3E50"
C_MUTED     = "#7F8C8D"
C_SUCCESS   = "#27AE60"
C_DANGER    = "#E74C3C"
C_WARNING   = "#F39C12"
C_INFO      = "#2980B9"
C_ACCENT    = "#8B1A1A"
C_PURPLE    = "#8E44AD"
C_TEAL      = "#16A085"
C_ORANGE    = "#D35400"

FONT_TITLE  = "Segoe UI Semibold" if sys.platform == "win32" else "Arial"
FONT_BODY   = "Segoe UI"          if sys.platform == "win32" else "Arial"

NAV_WIDTH   = 240   # req #4 — wider nav

# ══════════════════════════════════════════════════════════════════════════════
#  TRANSLATIONS
# ══════════════════════════════════════════════════════════════════════════════
_LANG: dict = {}
_LANG["English"] = {
    "app_title":"Barcode Verification System","login":"Login","logout":"Logout",
    "username":"Username","password":"Password","sign_in":"Sign In",
    "admin":"Admin","operator":"Operator","dashboard":"Dashboard",
    "projects":"Projects","products":"Products","scanning":"Scanning",
    "logs":"Scan Logs","settings":"Settings","tools":"Tools","about":"About Developer",
    "add":"Add","edit":"Edit","delete":"Delete","save":"Save","cancel":"Cancel",
    "export":"Export Project","import_btn":"Import Project","configure":"Configure",
    "project_name":"Project Name","customer":"Customer",
    "product_name":"Product Name","barcode_pattern":"Barcode Pattern",
    "match_type":"Match Type","exact":"Exact","contains":"Contains",
    "starts_with":"Starts With","ends_with":"Ends With","regex":"Regex",
    "label_dimensions":"Label Dimensions (mm)","label_color":"Label Colour",
    "reference_image":"Reference Image","work_instruction":"Work Instruction",
    "attach_image":"Attach Image","attach_wi":"Attach Work Instruction",
    "scan_barcode":"Scan / Enter Barcode","submit":"Submit",
    "remarks":"Remarks (Optional)","pass_str":"PASS","fail_str":"FAIL",
    "operators":"Operators","role":"Role","full_name":"Full Name",
    "select_project":"— Select Project —","select_product":"— Select Product —",
    "master_data":"Master Data","open_wi":"Open Work Instruction",
    "language":"Language",
    "scan_history":"Scan History","status":"Status","timestamp":"Timestamp",
    "welcome":"Welcome","invalid_login":"Invalid username or password.",
    "confirm_delete":"Are you sure you want to delete this record?",
    "success":"Success","error":"Error","warning":"Warning",
    "required_fields":"Please fill all required fields.",
    "choose_color":"Choose Colour","browse":"Browse","zoom_hint":"Click image to zoom",
    "barcode_pass":"✓  BARCODE  VERIFIED","barcode_fail":"✗  BARCODE  MISMATCH",
    "no_project":"Please select a Project first.","no_product":"Please select a Product.",
    "export_ok":"Exported successfully.","import_ok":"Imported successfully.",
    "total_scans":"Total Scans","passed":"Passed","failed":"Failed",
    "active":"Active","inactive":"Inactive","change_password":"Change Password",
    "new_password":"New Password","confirm_password":"Confirm Password",
    "password_mismatch":"Passwords do not match.","operator_added":"Operator added.",
    "operator_updated":"Operator updated.","operator_deleted":"Operator deleted.",
    "project_added":"Project added.","project_updated":"Project updated.",
    "project_deleted":"Project deleted.","product_added":"Product added.",
    "product_updated":"Product updated.","product_deleted":"Product deleted.",
    "no_wi":"No work instruction attached for this product.",
    "remove_image":"Remove Image","remove_wi":"Remove Work Instruction",
    "label_info":"Label Info","scan_result":"Scan Result",
    "today_scans":"Today's Scans","pass_rate":"Pass Rate",
    "recent_activity":"Recent Activity","shift_summary":"Shift Summary",
    "description":"Description","refresh":"Refresh","clear":"Clear",
    "export_logs":"Export Logs (CSV)","print":"Print",
    "select_color":"Select Colour","color_preview":"Colour Preview",
    "close":"Close","search":"Search",
    "filter_by":"Filter by","all":"All","date_range":"Date Range",
    "from_date":"From","to_date":"To","apply_filter":"Apply Filter",
    "reset_filter":"Reset","no_records":"No records found.",
    "rows":"rows","of":"of","operator_name":"Operator",
    "barcode_rows":"Barcode Rows","row_name":"Row Name","barcode_length":"Barcode Length",
    "barcode_type":"Type","constant":"Constant","variable":"Variable",
    "fixed_positions":"Fixed Positions (e.g. 1-3 or 1,2,4)","serial_row":"Serial Number Row",
    "serial_start":"Serial Start Position","serial_end":"Serial End Position",
    "scan_first_label":"STEP 1 — Scan FIRST Label","scan_last_label":"STEP 3 — Scan LAST Label",
    "start_printing":"STEP 2 — Start Printing (external)","printing_done":"Mark Printing Done",
    "quantity":"Quantity","first_serial":"First Serial","last_serial":"Last Serial",
    "session_complete":"Session Complete","new_session":"New Session",
    "row_validation":"Row Validation","first_label":"First Label","last_label":"Last Label",
    "calculated_qty":"Calculated Quantity","session_log":"Session Log",
}
_LANG["Hindi"]   = {**_LANG["English"],
    "app_title":"बारकोड सत्यापन प्रणाली","login":"लॉगिन","logout":"लॉगआउट",
    "username":"उपयोगकर्ता नाम","password":"पासवर्ड","sign_in":"साइन इन",
    "dashboard":"डैशबोर्ड","projects":"परियोजनाएं","products":"उत्पाद",
    "scanning":"स्कैनिंग","logs":"स्कैन लॉग","welcome":"स्वागत है",
    "operator_name":"ऑपरेटर","about":"डेवलपर के बारे में",
}
_LANG["Kannada"] = {**_LANG["English"],
    "app_title":"ಬಾರ್‌ಕೋಡ್ ಪರಿಶೀಲನಾ ವ್ಯವಸ್ಥೆ","login":"ಲಾಗಿನ್","logout":"ಲಾಗ್ ಔಟ್",
    "username":"ಬಳಕೆದಾರ ಹೆಸರು","password":"ಪಾಸ್‌ವರ್ಡ್","sign_in":"ಸೈನ್ ಇನ್",
    "dashboard":"ಡ್ಯಾಶ್‌ಬೋರ್ಡ್","projects":"ಯೋಜನೆಗಳು","products":"ಉತ್ಪನ್ನಗಳು",
    "scanning":"ಸ್ಕ್ಯಾನಿಂಗ್","logs":"ಸ್ಕ್ಯಾನ್ ಲಾಗ್‌ಗಳು","welcome":"ಸ್ವಾಗತ",
    "operator_name":"ಆಪರೇಟರ್","about":"ಡೆವಲಪರ್ ಬಗ್ಗೆ",
}

_current_lang = "English"

def tr(key: str) -> str:
    return _LANG.get(_current_lang, _LANG["English"]).get(key, key)

def set_language(lang: str):
    global _current_lang
    if lang in _LANG:
        _current_lang = lang


# ══════════════════════════════════════════════════════════════════════════════
#  DATABASE
# ══════════════════════════════════════════════════════════════════════════════
DB_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "kaynes_bvs.db")

def _hash(pw: str) -> str:
    return hashlib.sha256(pw.encode()).hexdigest()

def _now() -> str:
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def get_db():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_db() as db:
        db.executescript("""
        PRAGMA foreign_keys = ON;
        CREATE TABLE IF NOT EXISTS operators (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            username    TEXT UNIQUE NOT NULL,
            password_h  TEXT NOT NULL,
            full_name   TEXT NOT NULL,
            role        TEXT NOT NULL DEFAULT 'operator',
            active      INTEGER NOT NULL DEFAULT 1,
            created_at  TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS projects (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            name        TEXT NOT NULL,
            customer    TEXT NOT NULL,
            active      INTEGER NOT NULL DEFAULT 1,
            created_at  TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS products (
            id               INTEGER PRIMARY KEY AUTOINCREMENT,
            project_id       INTEGER NOT NULL,
            name             TEXT NOT NULL,
            label_dimensions TEXT,
            label_color      TEXT,
            ref_image_data   TEXT,
            ref_image_ext    TEXT,
            wi_data          TEXT,
            wi_name          TEXT,
            active           INTEGER NOT NULL DEFAULT 1,
            created_at       TEXT NOT NULL,
            FOREIGN KEY (project_id) REFERENCES projects(id)
        );
        CREATE TABLE IF NOT EXISTS barcode_rows (
            id              INTEGER PRIMARY KEY AUTOINCREMENT,
            product_id      INTEGER NOT NULL,
            row_order       INTEGER NOT NULL DEFAULT 0,
            row_name        TEXT NOT NULL,
            barcode_length  INTEGER NOT NULL DEFAULT 0,
            barcode_type    TEXT NOT NULL DEFAULT 'constant',
            constant_value  TEXT,
            fixed_positions TEXT,
            is_serial_row   INTEGER NOT NULL DEFAULT 0,
            serial_start    INTEGER,
            serial_end      INTEGER,
            FOREIGN KEY (product_id) REFERENCES products(id)
        );
        CREATE TABLE IF NOT EXISTS scan_sessions (
            id              INTEGER PRIMARY KEY AUTOINCREMENT,
            operator_id     INTEGER NOT NULL,
            project_id      INTEGER NOT NULL,
            product_id      INTEGER NOT NULL,
            first_scan_data TEXT NOT NULL,
            last_scan_data  TEXT,
            first_serial    TEXT,
            last_serial     TEXT,
            quantity        INTEGER,
            status          TEXT NOT NULL DEFAULT 'IN_PROGRESS',
            remarks         TEXT,
            started_at      TEXT NOT NULL,
            completed_at    TEXT,
            FOREIGN KEY (operator_id) REFERENCES operators(id),
            FOREIGN KEY (project_id)  REFERENCES projects(id),
            FOREIGN KEY (product_id)  REFERENCES products(id)
        );
        """)
        try:
            db.execute(
                "INSERT INTO operators (username,password_h,full_name,role,active,created_at)"
                " VALUES (?,?,?,?,?,?)",
                ("admin", _hash("admin123"), "Administrator", "admin", 1, _now()))
            db.commit()
        except sqlite3.IntegrityError:
            pass

# ─── Operator helpers ─────────────────────────────────────────────────────────
def db_get_operators():
    with get_db() as db:
        return [dict(r) for r in db.execute(
            "SELECT * FROM operators ORDER BY role DESC, full_name")]

def db_add_operator(username, password, full_name, role):
    with get_db() as db:
        db.execute(
            "INSERT INTO operators (username,password_h,full_name,role,active,created_at)"
            " VALUES (?,?,?,?,1,?)",
            (username, _hash(password), full_name, role, _now()))
        db.commit()

def db_update_operator(op_id, username, full_name, role, active):
    with get_db() as db:
        db.execute("UPDATE operators SET username=?,full_name=?,role=?,active=? WHERE id=?",
                   (username, full_name, role, active, op_id))
        db.commit()

def db_change_password(op_id, new_pw):
    with get_db() as db:
        db.execute("UPDATE operators SET password_h=? WHERE id=?", (_hash(new_pw), op_id))
        db.commit()

def db_delete_operator(op_id):
    with get_db() as db:
        db.execute("DELETE FROM operators WHERE id=?", (op_id,)); db.commit()

def db_authenticate(username, password):
    with get_db() as db:
        row = db.execute(
            "SELECT * FROM operators WHERE username=? AND password_h=? AND active=1",
            (username, _hash(password))).fetchone()
        return dict(row) if row else None

# ─── Project helpers ───────────────────────────────────────────────────────────
def db_get_projects(active_only=True):
    with get_db() as db:
        q = "SELECT * FROM projects"
        if active_only: q += " WHERE active=1"
        q += " ORDER BY name"
        return [dict(r) for r in db.execute(q)]

def db_add_project(name, customer):
    with get_db() as db:
        db.execute("INSERT INTO projects (name,customer,active,created_at) VALUES (?,?,1,?)",
                   (name, customer, _now())); db.commit()

def db_update_project(proj_id, name, customer):
    with get_db() as db:
        db.execute("UPDATE projects SET name=?,customer=? WHERE id=?", (name, customer, proj_id))
        db.commit()

def db_delete_project(proj_id):
    with get_db() as db:
        db.execute("DELETE FROM products WHERE project_id=?", (proj_id,))
        db.execute("DELETE FROM projects WHERE id=?", (proj_id,)); db.commit()

def db_export_project(proj_id) -> dict:
    with get_db() as db:
        proj = dict(db.execute("SELECT * FROM projects WHERE id=?", (proj_id,)).fetchone())
        products = [dict(r) for r in db.execute(
            "SELECT * FROM products WHERE project_id=?", (proj_id,))]
        for p in products:
            p["barcode_rows"] = [dict(r) for r in db.execute(
                "SELECT * FROM barcode_rows WHERE product_id=? ORDER BY row_order", (p["id"],))]
    return {"project": proj, "products": products}

def db_import_project(data: dict):
    proj = data["project"]
    with get_db() as db:
        cur = db.execute(
            "INSERT INTO projects (name,customer,active,created_at) VALUES (?,?,1,?)",
            (proj["name"]+" (Imported)", proj["customer"], _now()))
        new_pid = cur.lastrowid
        for p in data.get("products", []):
            cur2 = db.execute(
                "INSERT INTO products (project_id,name,label_dimensions,label_color,"
                "ref_image_data,ref_image_ext,wi_data,wi_name,active,created_at)"
                " VALUES (?,?,?,?,?,?,?,?,1,?)",
                (new_pid, p["name"], p.get("label_dimensions"), p.get("label_color"),
                 p.get("ref_image_data"), p.get("ref_image_ext"),
                 p.get("wi_data"), p.get("wi_name"), _now()))
            npid = cur2.lastrowid
            for row in p.get("barcode_rows", []):
                db.execute(
                    "INSERT INTO barcode_rows (product_id,row_order,row_name,barcode_length,"
                    "barcode_type,constant_value,fixed_positions,is_serial_row,serial_start,serial_end)"
                    " VALUES (?,?,?,?,?,?,?,?,?,?)",
                    (npid, row["row_order"], row["row_name"], row["barcode_length"],
                     row["barcode_type"], row.get("constant_value"),
                     row.get("fixed_positions"), row.get("is_serial_row",0),
                     row.get("serial_start"), row.get("serial_end")))
        db.commit()

# ─── Product helpers ───────────────────────────────────────────────────────────
def db_get_products(project_id, active_only=True):
    with get_db() as db:
        q = "SELECT * FROM products WHERE project_id=?"
        if active_only: q += " AND active=1"
        q += " ORDER BY name"
        return [dict(r) for r in db.execute(q, (project_id,))]

def db_add_product(project_id, name, label_dim, label_col, img_data, img_ext, wi_data, wi_name):
    with get_db() as db:
        cur = db.execute(
            "INSERT INTO products (project_id,name,label_dimensions,label_color,"
            "ref_image_data,ref_image_ext,wi_data,wi_name,active,created_at)"
            " VALUES (?,?,?,?,?,?,?,?,1,?)",
            (project_id, name, label_dim, label_col, img_data, img_ext, wi_data, wi_name, _now()))
        db.commit()
        return cur.lastrowid

def db_update_product(prod_id, name, label_dim, label_col, img_data, img_ext, wi_data, wi_name):
    with get_db() as db:
        db.execute(
            "UPDATE products SET name=?,label_dimensions=?,label_color=?,"
            "ref_image_data=?,ref_image_ext=?,wi_data=?,wi_name=? WHERE id=?",
            (name, label_dim, label_col, img_data, img_ext, wi_data, wi_name, prod_id))
        db.commit()

def db_delete_product(prod_id):
    with get_db() as db:
        db.execute("DELETE FROM barcode_rows WHERE product_id=?", (prod_id,))
        db.execute("DELETE FROM products WHERE id=?", (prod_id,)); db.commit()

# ─── Barcode row helpers ───────────────────────────────────────────────────────
def db_get_barcode_rows(product_id):
    with get_db() as db:
        return [dict(r) for r in db.execute(
            "SELECT * FROM barcode_rows WHERE product_id=? ORDER BY row_order", (product_id,))]

def db_save_barcode_rows(product_id, rows: list):
    with get_db() as db:
        db.execute("DELETE FROM barcode_rows WHERE product_id=?", (product_id,))
        for i, row in enumerate(rows):
            db.execute(
                "INSERT INTO barcode_rows (product_id,row_order,row_name,barcode_length,"
                "barcode_type,constant_value,fixed_positions,is_serial_row,serial_start,serial_end)"
                " VALUES (?,?,?,?,?,?,?,?,?,?)",
                (product_id, i, row["row_name"], row["barcode_length"], row["barcode_type"],
                 row.get("constant_value",""), row.get("fixed_positions",""),
                 int(row.get("is_serial_row", False)),
                 row.get("serial_start"), row.get("serial_end")))
        db.commit()

# ─── Session helpers ───────────────────────────────────────────────────────────
def db_add_session(operator_id, project_id, product_id, first_scan_data,
                   last_scan_data, first_serial, last_serial, quantity, remarks):
    with get_db() as db:
        db.execute(
            "INSERT INTO scan_sessions (operator_id,project_id,product_id,first_scan_data,"
            "last_scan_data,first_serial,last_serial,quantity,status,remarks,started_at,completed_at)"
            " VALUES (?,?,?,?,?,?,?,?,'COMPLETE',?,?,?)",
            (operator_id, project_id, product_id,
             json.dumps(first_scan_data),
             json.dumps(last_scan_data) if last_scan_data else None,
             first_serial, last_serial, quantity, remarks, _now(), _now()))
        db.commit()

def db_get_sessions(project_id=None, product_id=None, operator_id=None,
                    from_date=None, to_date=None, limit=500):
    with get_db() as db:
        q = """SELECT s.*, o.full_name AS op_name, pj.name AS proj_name, pd.name AS prod_name
               FROM scan_sessions s
               JOIN operators o  ON o.id = s.operator_id
               JOIN projects  pj ON pj.id = s.project_id
               JOIN products  pd ON pd.id = s.product_id
               WHERE 1=1"""
        params = []
        if project_id:  q += " AND s.project_id=?";  params.append(project_id)
        if product_id:  q += " AND s.product_id=?";  params.append(product_id)
        if operator_id: q += " AND s.operator_id=?"; params.append(operator_id)
        if from_date:   q += " AND s.started_at>=?"; params.append(from_date)
        if to_date:     q += " AND s.started_at<=?"; params.append(to_date+" 23:59:59")
        q += " ORDER BY s.started_at DESC LIMIT ?"; params.append(limit)
        return [dict(r) for r in db.execute(q, params)]

def db_today_stats():
    today = datetime.date.today().strftime("%Y-%m-%d")
    with get_db() as db:
        total = db.execute(
            "SELECT COUNT(*) FROM scan_sessions WHERE started_at LIKE ? AND status='COMPLETE'",
            (today+"%",)).fetchone()[0]
        qty = db.execute(
            "SELECT COALESCE(SUM(quantity),0) FROM scan_sessions "
            "WHERE started_at LIKE ? AND status='COMPLETE'",
            (today+"%",)).fetchone()[0]
    return total, qty


# ══════════════════════════════════════════════════════════════════════════════
#  BARCODE VALIDATION ENGINE
# ══════════════════════════════════════════════════════════════════════════════
def parse_positions(pos_str: str) -> list:
    positions = []
    if not pos_str: return positions
    for part in pos_str.replace(" ","").split(","):
        if "-" in part:
            a, b = part.split("-",1)
            try: positions.extend(range(int(a), int(b)+1))
            except ValueError: pass
        else:
            try: positions.append(int(part))
            except ValueError: pass
    return sorted(set(positions))

def validate_row(scanned: str, row_def: dict) -> tuple:
    btype  = row_def.get("barcode_type","constant")
    length = row_def.get("barcode_length",0)
    name   = row_def.get("row_name","Row")
    if length and len(scanned) != length:
        return False, f"{name}: Expected length {length}, got {len(scanned)}"
    if btype == "constant":
        expected = row_def.get("constant_value","")
        if scanned != expected:
            return False, f"{name}: Expected '{expected}', got '{scanned}'"
        return True, "OK"
    elif btype == "variable":
        fixed_pos_str = row_def.get("fixed_positions","")
        constant_val  = row_def.get("constant_value","")
        positions = parse_positions(fixed_pos_str)
        if positions and constant_val:
            for pos in positions:
                idx = pos-1
                if idx < 0 or idx >= len(scanned):
                    return False, f"{name}: Position {pos} out of range"
                if idx >= len(constant_val):
                    return False, f"{name}: Reference string too short for pos {pos}"
                if scanned[idx] != constant_val[idx]:
                    return False, (f"{name}: Pos {pos} mismatch — "
                                   f"expected '{constant_val[idx]}', got '{scanned[idx]}'")
        return True, "OK"
    return True, "OK"

def extract_serial(scanned: str, row_def: dict):
    start = row_def.get("serial_start")
    end   = row_def.get("serial_end")
    if start is None or end is None: return None
    try:
        s = int(start)-1
        e = int(end)
        return scanned[s:e]
    except Exception: return None

def calc_quantity(first_serial: str, last_serial: str):
    try: return int(last_serial)-int(first_serial)+1
    except Exception: return None


# ══════════════════════════════════════════════════════════════════════════════
#  STYLED HELPERS
# ══════════════════════════════════════════════════════════════════════════════
def _msg_box(parent, kind: str, title: str, text: str):
    """All popups — OK/Yes/No button always visible with dark navy bg + white text."""
    mb = QMessageBox(parent)
    mb.setWindowTitle(title)
    mb.setText(text)
    if kind == "info":    mb.setIcon(QMessageBox.Information)
    elif kind == "warn":  mb.setIcon(QMessageBox.Warning)
    elif kind == "crit":  mb.setIcon(QMessageBox.Critical)
    elif kind == "q":     mb.setIcon(QMessageBox.Question)
    mb.setStandardButtons(QMessageBox.Ok if kind != "q" else QMessageBox.Yes | QMessageBox.No)
    # Force complete style override — palette inheritance from parent can make buttons white-on-white
    mb.setStyleSheet(f"""
        QMessageBox {{
            background-color: {C_CARD};
            color: {C_TEXT};
        }}
        QMessageBox QLabel {{
            color: {C_TEXT};
            font-size: 11pt;
            background-color: transparent;
        }}
        QMessageBox QPushButton {{
            background-color: {C_NAVY};
            color: white;
            border: none;
            border-radius: 6px;
            padding: 8px 28px;
            font-weight: 700;
            font-size: 10pt;
            min-width: 90px;
            min-height: 34px;
        }}
        QMessageBox QPushButton:hover {{
            background-color: {C_RED};
            color: white;
        }}
        QMessageBox QPushButton:pressed {{
            background-color: {C_RED_DARK};
            color: white;
        }}
    """)
    return mb.exec_()

def make_btn(label: str, color: str = C_RED, text_color: str = "white",
             icon: str = None, small: bool = False) -> QPushButton:
    btn = QPushButton(label)
    h = 32 if small else 38
    btn.setFixedHeight(h)
    if icon:
        btn.setIcon(QApplication.style().standardIcon(getattr(QStyle, icon)))
    btn.setStyleSheet(f"""
        QPushButton {{
            background:{color}; color:{text_color};
            border:none; border-radius:6px;
            padding:0 18px; font-weight:600; font-size:10pt;
        }}
        QPushButton:hover   {{ background:{_darken(color,20)}; }}
        QPushButton:pressed {{ background:{_darken(color,40)}; }}
        QPushButton:disabled {{ background:#CCCCCC; color:#888; }}
    """)
    return btn

def _darken(hex_col: str, amt: int = 20) -> str:
    hex_col = hex_col.lstrip("#")
    r,g,b = int(hex_col[0:2],16), int(hex_col[2:4],16), int(hex_col[4:6],16)
    r,g,b = max(0,r-amt), max(0,g-amt), max(0,b-amt)
    return f"#{r:02x}{g:02x}{b:02x}"

def make_section_header(title: str) -> QLabel:
    lbl = QLabel(title)
    lbl.setStyleSheet(f"""
        QLabel {{
            color:{C_TEXT}; font-size:14pt; font-weight:700;
            padding-bottom:4px; border-bottom:2px solid {C_RED};
        }}
    """)
    return lbl

def make_page_header(title: str, subtitle: str = "", operator: dict = None) -> QFrame:
    """req #13 — consistent page header across all pages (except scanning)."""
    f = QFrame()
    f.setStyleSheet(f"""
        QFrame {{
            background: qlineargradient(x1:0,y1:0,x2:1,y2:0,
                stop:0 {C_RED_DARK}, stop:1 {C_NAVY});
            border-radius:10px;
        }}
    """)
    f.setFixedHeight(64)
    lay = QHBoxLayout(f); lay.setContentsMargins(20,0,20,0)
    t_lay = QVBoxLayout(); t_lay.setSpacing(1)
    title_lbl = QLabel(title)
    title_lbl.setStyleSheet("color:white; font-size:14pt; font-weight:700; background:transparent;")
    t_lay.addWidget(title_lbl)
    if subtitle:
        sub_lbl = QLabel(subtitle)
        sub_lbl.setStyleSheet("color:rgba(255,255,255,0.70); font-size:9pt; background:transparent;")
        t_lay.addWidget(sub_lbl)
    lay.addLayout(t_lay); lay.addStretch()
    if operator:
        op_lbl = QLabel(f"👤  {operator['full_name']}  ·  {operator['role'].capitalize()}")
        op_lbl.setStyleSheet("color:rgba(255,255,255,0.80); font-size:9pt; background:transparent;")
        lay.addWidget(op_lbl)
    # Dev credit
    dev_lbl = QLabel("Developed by Shrinidhi S")
    dev_lbl.setStyleSheet("color:rgba(255,255,255,0.45); font-size:8pt; background:transparent;")
    lay.addWidget(dev_lbl)
    return f

def make_card(parent=None) -> QFrame:
    f = QFrame(parent)
    f.setStyleSheet(f"""
        QFrame {{
            background:{C_CARD}; border-radius:10px;
            border:1px solid {C_BORDER};
        }}
    """)
    f.setFrameShape(QFrame.StyledPanel)
    return f

def make_table(columns: list) -> QTableWidget:
    t = QTableWidget()
    t.setColumnCount(len(columns))
    t.setHorizontalHeaderLabels(columns)
    t.setSelectionBehavior(QAbstractItemView.SelectRows)
    t.setEditTriggers(QAbstractItemView.NoEditTriggers)
    t.setAlternatingRowColors(True)
    t.verticalHeader().setVisible(False)
    t.horizontalHeader().setStretchLastSection(True)
    t.setSortingEnabled(True)
    t.setStyleSheet(f"""
        QTableWidget {{
            background:{C_CARD}; border:1px solid {C_BORDER};
            border-radius:8px; gridline-color:{C_BORDER}; font-size:10pt;
        }}
        QTableWidget::item {{ padding:8px; color:{C_TEXT}; }}
        QTableWidget::item:selected {{ background:{C_RED}; color:white; }}
        QHeaderView::section {{
            background:{C_NAVY}; color:white;
            padding:8px; border:none; font-weight:600;
        }}
        QTableWidget::item:alternate {{ background:#F7F8FA; }}
    """)
    return t

def status_item(text: str, status: str = None) -> QTableWidgetItem:
    item = QTableWidgetItem(text)
    item.setTextAlignment(Qt.AlignCenter)
    if status == "COMPLETE":
        item.setForeground(QColor(C_SUCCESS)); item.setFont(QFont(FONT_TITLE,10,QFont.Bold))
    elif status in ("FAIL","ERROR"):
        item.setForeground(QColor(C_DANGER));  item.setFont(QFont(FONT_TITLE,10,QFont.Bold))
    return item

def make_logo_pixmap(width=260, height=80) -> QPixmap:
    logo_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), "kaynes_logo.png")
    if os.path.exists(logo_file):
        pix = QPixmap(logo_file)
        return pix.scaled(width, height, Qt.KeepAspectRatio, Qt.SmoothTransformation)
    pix = QPixmap(width, height); pix.fill(Qt.transparent)
    p = QPainter(pix); p.setRenderHint(QPainter.Antialiasing)
    p.setBrush(QBrush(QColor(C_RED))); p.setPen(Qt.NoPen)
    p.drawRoundedRect(0,0,width,height,8,8)
    sym_w = 52; p.setBrush(QBrush(QColor("white")))
    from PyQt5.QtGui import QPolygon
    bolt_poly = QPolygon([
        QPoint(int(sym_w*0.3+8),10), QPoint(int(sym_w*0.1+8),height//2-2),
        QPoint(int(sym_w*0.5+8),height//2-2), QPoint(int(sym_w*0.2+8),height-10),
        QPoint(int(sym_w*0.7+8),height//2+2), QPoint(int(sym_w*0.9+8),height//2+2),
    ])
    p.drawPolygon(bolt_poly)
    p.setPen(QPen(QColor("white")))
    p.setFont(QFont(FONT_TITLE,18,QFont.Bold))
    p.drawText(QRect(sym_w+16,8,width-sym_w-20,height//2+4),
               Qt.AlignVCenter|Qt.AlignLeft,"KAYNES")
    p.setFont(QFont(FONT_BODY,9,QFont.Normal))
    p.drawText(QRect(sym_w+17,height//2+4,width-sym_w-20,height//2-8),
               Qt.AlignVCenter|Qt.AlignLeft,"ELECTRONICS")
    p.end()
    return pix


# ══════════════════════════════════════════════════════════════════════════════
#  ZOOM IMAGE DIALOG
# ══════════════════════════════════════════════════════════════════════════════
class ZoomImageDialog(QDialog):
    def __init__(self, img_data, ext, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Reference Image")
        self.setWindowFlags(Qt.Dialog|Qt.WindowCloseButtonHint)
        raw = base64.b64decode(img_data); pix = QPixmap(); pix.loadFromData(raw)
        screen = QApplication.primaryScreen().size()
        max_w,max_h = int(screen.width()*0.8),int(screen.height()*0.8)
        scaled = pix.scaled(max_w,max_h,Qt.KeepAspectRatio,Qt.SmoothTransformation)
        lbl = QLabel(); lbl.setPixmap(scaled); lbl.setAlignment(Qt.AlignCenter)
        lbl.setStyleSheet("background:#1C1C2E; border-radius:8px;")
        lbl.mousePressEvent = lambda e: self.accept()
        lay = QVBoxLayout(self); lay.setContentsMargins(8,8,8,8); lay.addWidget(lbl)
        lay.addWidget(QLabel("Click image to close")); self.adjustSize()

class ClickableImageLabel(QLabel):
    clicked = pyqtSignal()
    def __init__(self, hint="", parent=None):
        super().__init__(parent)
        self.setCursor(QCursor(Qt.PointingHandCursor))
        self.setAlignment(Qt.AlignCenter); self.setToolTip(hint)
    def mousePressEvent(self, event):
        if event.button()==Qt.LeftButton: self.clicked.emit()


# ══════════════════════════════════════════════════════════════════════════════
#  OPERATOR DIALOG  (req #3 — side-by-side list + form layout)
# ══════════════════════════════════════════════════════════════════════════════
class OperatorDialog(QDialog):
    def __init__(self, parent=None, operator: dict = None):
        super().__init__(parent)
        self.operator = operator
        self.setWindowTitle("Edit Operator" if operator else "Add Operator")
        self.setMinimumWidth(480)
        self.setStyleSheet(f"background:{C_BG};")
        lay = QVBoxLayout(self); lay.setSpacing(14); lay.setContentsMargins(24,24,24,24)

        title = QLabel("Edit Operator" if operator else "Add New Operator")
        title.setStyleSheet(f"font-size:14pt;font-weight:700;color:{C_TEXT};")
        lay.addWidget(title)

        # Dark header bar like reference image
        hdr = QFrame(); hdr.setStyleSheet(f"background:{C_NAVY}; border-radius:6px;")
        hdr.setFixedHeight(38)
        hdr_lay = QHBoxLayout(hdr); hdr_lay.setContentsMargins(14,0,14,0)
        _hdr_lbl = QLabel("FULL NAME")
        _hdr_lbl.setStyleSheet("color:#90CAF9; font-weight:700; font-size:9pt;")
        hdr_lay.addWidget(_hdr_lbl)
        lay.addWidget(hdr)

        fstyle = f"""QLineEdit {{
            border:1px solid {C_BORDER}; border-radius:6px;
            padding:0 12px; background:white; font-size:10pt; color:{C_TEXT};
        }}
        QLineEdit:focus {{ border:2px solid {C_RED}; }}"""
        cbstyle = f"QComboBox {{ border:1px solid {C_BORDER}; border-radius:6px; padding:0 12px; background:white; font-size:10pt; color:{C_TEXT}; }}"

        form = QFormLayout(); form.setSpacing(12); form.setLabelAlignment(Qt.AlignRight)
        lbl_style = f"font-weight:600; color:{C_MUTED}; font-size:9pt;"

        self.full_name = QLineEdit(); self.full_name.setFixedHeight(40); self.full_name.setStyleSheet(fstyle)
        self.username  = QLineEdit(); self.username.setFixedHeight(40);  self.username.setStyleSheet(fstyle)
        self.role_cb   = QComboBox(); self.role_cb.addItems(["OPERATOR","ADMIN"])
        self.role_cb.setFixedHeight(40); self.role_cb.setStyleSheet(cbstyle)
        self.active_cb = QCheckBox("  Active"); self.active_cb.setChecked(True)
        self.active_cb.setStyleSheet(f"color:{C_SUCCESS}; font-weight:700; font-size:10pt;")
        self.pw_edit  = QLineEdit(); self.pw_edit.setEchoMode(QLineEdit.Password)
        self.pw_edit.setFixedHeight(40); self.pw_edit.setStyleSheet(fstyle)
        self.pw_edit.setPlaceholderText("Leave blank to keep current" if operator else "Required")
        self.pw2_edit = QLineEdit(); self.pw2_edit.setEchoMode(QLineEdit.Password)
        self.pw2_edit.setFixedHeight(40); self.pw2_edit.setStyleSheet(fstyle)
        self.pw2_edit.setPlaceholderText("Confirm password")

        def lbl(t): l=QLabel(t); l.setStyleSheet(lbl_style); return l
        form.addRow(lbl("FULL NAME"),    self.full_name)
        form.addRow(lbl("USERNAME"),     self.username)
        form.addRow(lbl("ROLE"),         self.role_cb)
        form.addRow(lbl(""),             self.active_cb)
        form.addRow(lbl("PASSWORD  (blank = keep current)" if operator else "PASSWORD"), self.pw_edit)
        form.addRow(lbl("CONFIRM"),      self.pw2_edit)
        lay.addLayout(form)

        if operator:
            self.full_name.setText(operator["full_name"])
            self.username.setText(operator["username"])
            self.role_cb.setCurrentText(operator["role"].upper())
            self.active_cb.setChecked(bool(operator["active"]))

        # Save button — green like reference image
        save_btn = QPushButton("Save"); save_btn.setFixedHeight(46)
        save_btn.setStyleSheet(f"""
            QPushButton {{ background:{C_SUCCESS}; color:white; border:none;
                           border-radius:8px; font-size:13pt; font-weight:700; }}
            QPushButton:hover {{ background:#1e8449; }}
        """)
        save_btn.clicked.connect(self._save)
        lay.addWidget(save_btn)

        clr_btn = QPushButton("Clear / New"); clr_btn.setFixedHeight(34)
        clr_btn.setStyleSheet(f"QPushButton {{ background:transparent; color:{C_MUTED}; border:none; font-size:10pt; }}")
        clr_btn.clicked.connect(self._clear)
        lay.addWidget(clr_btn, alignment=Qt.AlignCenter)

    def _clear(self):
        for w in [self.full_name, self.username, self.pw_edit, self.pw2_edit]: w.clear()
        self.role_cb.setCurrentIndex(0); self.active_cb.setChecked(True)

    def _save(self):
        name   = self.full_name.text().strip()
        user   = self.username.text().strip()
        role   = self.role_cb.currentText().lower()
        active = int(self.active_cb.isChecked())
        pw     = self.pw_edit.text()
        pw2    = self.pw2_edit.text()
        if not name or not user:
            _msg_box(self,"warn",tr("warning"),tr("required_fields")); return
        if pw != pw2:
            _msg_box(self,"warn",tr("warning"),tr("password_mismatch")); return
        if not self.operator and not pw:
            _msg_box(self,"warn",tr("warning"),tr("required_fields")); return
        try:
            if self.operator:
                db_update_operator(self.operator["id"],user,name,role,active)
                if pw: db_change_password(self.operator["id"],pw)
                _msg_box(self,"info",tr("success"),tr("operator_updated"))
            else:
                db_add_operator(user,pw,name,role)
                _msg_box(self,"info",tr("success"),tr("operator_added"))
            self.accept()
        except sqlite3.IntegrityError:
            _msg_box(self,"warn",tr("error"),f"Username '{user}' already exists.")


# ══════════════════════════════════════════════════════════════════════════════
#  PROJECT DIALOG
# ══════════════════════════════════════════════════════════════════════════════
class ProjectDialog(QDialog):
    def __init__(self, parent=None, project: dict = None):
        super().__init__(parent)
        self.project = project
        self.setWindowTitle(("Edit" if project else "Add") + " Project")
        self.setMinimumWidth(420); self.setStyleSheet(f"background:{C_BG};")
        lay = QVBoxLayout(self); lay.setSpacing(14); lay.setContentsMargins(24,24,24,24)
        title = QLabel(("Edit" if project else "Add") + " Project")
        title.setStyleSheet(f"font-size:14pt;font-weight:700;color:{C_TEXT};")
        lay.addWidget(title)
        fstyle = f"QLineEdit {{ border:1px solid {C_BORDER}; border-radius:6px; padding:0 10px; background:white; }} QLineEdit:focus {{ border:2px solid {C_RED}; }}"
        form = QFormLayout(); form.setSpacing(10); form.setLabelAlignment(Qt.AlignRight)
        self.name_e = QLineEdit(); self.name_e.setFixedHeight(36); self.name_e.setStyleSheet(fstyle)
        self.cust_e = QLineEdit(); self.cust_e.setFixedHeight(36); self.cust_e.setStyleSheet(fstyle)
        form.addRow(tr("project_name")+" *:", self.name_e)
        form.addRow(tr("customer")+" *:",     self.cust_e)
        lay.addLayout(form)
        if project: self.name_e.setText(project["name"]); self.cust_e.setText(project["customer"])
        btns = QHBoxLayout()
        save = make_btn(tr("save"),C_RED); save.clicked.connect(self._save)
        canc = make_btn(tr("cancel"),"#6C757D"); canc.clicked.connect(self.reject)
        btns.addWidget(canc); btns.addWidget(save); lay.addLayout(btns)

    def _save(self):
        name = self.name_e.text().strip(); cust = self.cust_e.text().strip()
        if not name or not cust: _msg_box(self,"warn",tr("warning"),tr("required_fields")); return
        if self.project:
            db_update_project(self.project["id"],name,cust)
            _msg_box(self,"info",tr("success"),tr("project_updated"))
        else:
            db_add_project(name,cust)
            _msg_box(self,"info",tr("success"),tr("project_added"))
        self.accept()


# ══════════════════════════════════════════════════════════════════════════════
#  BARCODE ROW WIDGET  (req #9 — manual length entry, serial only on variable)
# ══════════════════════════════════════════════════════════════════════════════
class BarcodeRowWidget(QFrame):
    deleted = pyqtSignal(object)

    def __init__(self, row_num: int, data: dict = None, parent=None):
        super().__init__(parent)
        self.row_num = row_num
        self.setStyleSheet(f"""
            QFrame {{ background:#F7F9FC; border:1px solid {C_BORDER}; border-radius:8px; }}
        """)
        lay = QVBoxLayout(self); lay.setContentsMargins(14,10,14,10); lay.setSpacing(8)

        # Header
        hdr = QHBoxLayout()
        self.num_lbl = QLabel(f"Row {row_num}")
        self.num_lbl.setStyleSheet(f"font-weight:700; color:{C_NAVY}; font-size:11pt; border:none;")
        hdr.addWidget(self.num_lbl); hdr.addStretch()
        del_btn = make_btn("✕",C_DANGER,small=True); del_btn.setFixedWidth(32)
        del_btn.clicked.connect(lambda: self.deleted.emit(self))
        hdr.addWidget(del_btn); lay.addLayout(hdr)

        fstyle = f"""QLineEdit {{ border:1px solid {C_BORDER}; border-radius:5px;
                     padding:0 8px; background:white; font-size:10pt; color:{C_TEXT}; }}
                    QLineEdit:focus {{ border:2px solid {C_RED}; }}"""
        cbstyle = f"QComboBox {{ border:1px solid {C_BORDER}; border-radius:5px; padding:0 8px; background:white; font-size:10pt; color:{C_TEXT}; }}"

        g = QGridLayout(); g.setSpacing(8)

        g.addWidget(QLabel("Row Name *:"), 0, 0)
        self.name_e = QLineEdit(); self.name_e.setFixedHeight(32); self.name_e.setStyleSheet(fstyle)
        self.name_e.setPlaceholderText("e.g. Customer Part No / Serial No")
        g.addWidget(self.name_e, 0, 1, 1, 3)

        g.addWidget(QLabel("Length:"), 1, 0)
        # req #9 — completely manual text entry for length
        self.len_e = QLineEdit(); self.len_e.setFixedHeight(32); self.len_e.setStyleSheet(fstyle)
        self.len_e.setPlaceholderText("Enter exact length (0 = any)")
        g.addWidget(self.len_e, 1, 1)

        g.addWidget(QLabel("Type:"), 1, 2)
        self.type_cb = QComboBox(); self.type_cb.addItems(["Constant","Variable"])
        self.type_cb.setFixedHeight(32); self.type_cb.setStyleSheet(cbstyle)
        self.type_cb.currentIndexChanged.connect(self._on_type_changed)
        g.addWidget(self.type_cb, 1, 3)

        self.const_lbl = QLabel("Constant Value *:")
        self.const_e = QLineEdit(); self.const_e.setFixedHeight(32); self.const_e.setStyleSheet(fstyle)
        self.const_e.setPlaceholderText("Must match exactly every scan")
        g.addWidget(self.const_lbl, 2, 0)
        g.addWidget(self.const_e, 2, 1, 1, 3)

        self.fixpos_lbl = QLabel("Fixed Positions:")
        self.fixpos_e = QLineEdit(); self.fixpos_e.setFixedHeight(32); self.fixpos_e.setStyleSheet(fstyle)
        self.fixpos_e.setPlaceholderText("e.g. 1-2 or 1,3,5  (1-based index)")
        g.addWidget(self.fixpos_lbl, 3, 0)
        g.addWidget(self.fixpos_e, 3, 1, 1, 3)

        # req #9 — serial checkbox ONLY shown when type = Variable
        self.serial_cb = QCheckBox("  🔢  This row contains the Serial Number")
        self.serial_cb.setStyleSheet(f"border:none; font-weight:600; color:{C_PURPLE}; font-size:10pt;")
        self.serial_cb.stateChanged.connect(self._on_serial_changed)
        g.addWidget(self.serial_cb, 4, 0, 1, 4)

        self.sstart_lbl = QLabel("Serial Start Position:")
        self.sstart_e = QLineEdit(); self.sstart_e.setFixedHeight(32); self.sstart_e.setStyleSheet(fstyle)
        self.sstart_e.setPlaceholderText("e.g. 10  (1-based)")
        self.sstart_e.setMaxLength(5)
        self.send_lbl = QLabel("Serial End Position:")
        self.send_e = QLineEdit(); self.send_e.setFixedHeight(32); self.send_e.setStyleSheet(fstyle)
        self.send_e.setPlaceholderText("e.g. 14  (1-based)")
        self.send_e.setMaxLength(5)
        # Only allow digit input
        from PyQt5.QtGui import QIntValidator
        _int_validator = QIntValidator(1, 9999, self)
        self.sstart_e.setValidator(_int_validator)
        self.send_e.setValidator(QIntValidator(1, 9999, self))
        g.addWidget(self.sstart_lbl,5,0); g.addWidget(self.sstart_e,5,1)
        g.addWidget(self.send_lbl,5,2);   g.addWidget(self.send_e,5,3)

        lay.addLayout(g)

        if data:
            self.name_e.setText(data.get("row_name",""))
            self.len_e.setText(str(data.get("barcode_length",0) or ""))
            self.type_cb.setCurrentIndex(0 if data.get("barcode_type","constant")=="constant" else 1)
            self.const_e.setText(data.get("constant_value","") or "")
            self.fixpos_e.setText(data.get("fixed_positions","") or "")
            self.serial_cb.setChecked(bool(data.get("is_serial_row",False)))
            if data.get("serial_start"): self.sstart_e.setText(str(data["serial_start"]))
            if data.get("serial_end"):   self.send_e.setText(str(data["serial_end"]))

        self._on_type_changed()
        self._on_serial_changed()

    def _on_type_changed(self):
        is_var = self.type_cb.currentIndex()==1
        self.fixpos_lbl.setVisible(is_var); self.fixpos_e.setVisible(is_var)
        # req #9 — serial checkbox only visible for Variable rows
        self.serial_cb.setVisible(is_var)
        if not is_var:
            self.serial_cb.setChecked(False)
        self.const_lbl.setText("Fixed Characters:" if is_var else "Constant Value *:")
        self.const_e.setPlaceholderText(
            "Reference string for fixed positions" if is_var else "Must match exactly every scan")

    def _on_serial_changed(self):
        has_serial = self.serial_cb.isChecked()
        for w in [self.sstart_lbl,self.sstart_e,self.send_lbl,self.send_e]:
            w.setVisible(has_serial)

    def _get_length(self) -> int:
        try: return max(0, int(self.len_e.text().strip()))
        except: return 0

    def get_data(self) -> dict:
        return {
            "row_name":        self.name_e.text().strip(),
            "barcode_length":  self._get_length(),
            "barcode_type":    "constant" if self.type_cb.currentIndex()==0 else "variable",
            "constant_value":  self.const_e.text().strip() or None,
            "fixed_positions": self.fixpos_e.text().strip() or None,
            "is_serial_row":   self.serial_cb.isChecked(),
            "serial_start":    int(self.sstart_e.text()) if self.sstart_e.text().strip().isdigit() else None,
            "serial_end":      int(self.send_e.text())   if self.send_e.text().strip().isdigit()   else None,
        }

    def validate(self):
        """Validate all fields including serial position against barcode length."""
        if not self.name_e.text().strip():
            return f"Row {self.row_num}: Name is required."
        len_text = self.len_e.text().strip()
        if len_text and not len_text.isdigit():
            return f"Row {self.row_num} ({self.name_e.text().strip()}): Length must be a positive number."
        barcode_len = self._get_length()
        btype = self.type_cb.currentText()
        if btype == "Constant":
            if not self.const_e.text().strip():
                return f"Row {self.row_num} ({self.name_e.text().strip()}): Constant value is required."
            if barcode_len and len(self.const_e.text().strip()) != barcode_len:
                return (f"Row {self.row_num} ({self.name_e.text().strip()}): "
                        f"Constant value has {len(self.const_e.text().strip())} characters "
                        f"but configured length is {barcode_len}. They must match.")
        if self.serial_cb.isChecked():
            s_text = self.sstart_e.text().strip()
            e_text = self.send_e.text().strip()
            if not s_text.isdigit() or not e_text.isdigit():
                return f"Row {self.row_num}: Serial start and end positions must be positive numbers."
            s = int(s_text)
            e = int(e_text)
            if s < 1:
                return f"Row {self.row_num}: Serial start position must be ≥ 1."
            if e < 1:
                return f"Row {self.row_num}: Serial end position must be ≥ 1."
            if s > e:
                return f"Row {self.row_num}: Serial start position ({s}) must be ≤ end position ({e})."
            if barcode_len:
                if s > barcode_len:
                    return (f"Row {self.row_num}: Serial start position ({s}) "
                            f"exceeds barcode length ({barcode_len}).")
                if e > barcode_len:
                    return (f"Row {self.row_num}: Serial end position ({e}) "
                            f"exceeds barcode length ({barcode_len}). "
                            f"Max allowed: {barcode_len}.")
        return None


# ══════════════════════════════════════════════════════════════════════════════
#  PRODUCT DIALOG  (req #8 — wider dialog, req #9 improvements)
# ══════════════════════════════════════════════════════════════════════════════
class ProductDialog(QDialog):
    def __init__(self, parent=None, product: dict = None, project_id: int = None):
        super().__init__(parent)
        self.product    = product
        self.project_id = project_id or (product["project_id"] if product else None)
        self._img_data  = product["ref_image_data"] if product else None
        self._img_ext   = product["ref_image_ext"]  if product else None
        self._wi_data   = product["wi_data"]         if product else None
        self._wi_name   = product["wi_name"]         if product else None
        self._label_col = product["label_color"]     if product else None
        self._row_widgets = []

        self.setWindowTitle(("Edit" if product else "Add") + " Product")
        # Wider dialog so both tabs are fully readable
        self.setMinimumSize(920, 740)
        self.resize(950, 760)
        self.setStyleSheet(f"background:{C_BG};")

        outer = QVBoxLayout(self); outer.setContentsMargins(20,20,20,20); outer.setSpacing(12)

        title_row = QHBoxLayout()
        title = QLabel(("Edit" if product else "Add") + " Product")
        title.setStyleSheet(f"font-size:14pt;font-weight:700;color:{C_TEXT};")
        title_row.addWidget(title); title_row.addStretch()
        dev = QLabel("Developed by Shrinidhi S  |  QA Executive")
        dev.setStyleSheet(f"color:{C_MUTED}; font-size:8pt;")
        title_row.addWidget(dev); outer.addLayout(title_row)

        tabs = QTabWidget()
        tabs.setStyleSheet(f"""
            QTabWidget::pane {{ border:1px solid {C_BORDER}; border-radius:8px; background:white; }}
            QTabBar::tab {{
                padding:10px 28px; font-size:11pt; font-weight:600;
                border:1px solid {C_BORDER}; border-bottom:none;
                border-radius:6px 6px 0 0; background:#E8EBF0; color:{C_TEXT};
            }}
            QTabBar::tab:selected {{ background:{C_NAVY}; color:white; font-weight:700; }}
            QTabBar::tab:hover {{ background:{C_NAV_HOVER}; color:white; }}
        """)

        # ── TAB 1: Basic Info ───────────────────────────────────────────
        tab1 = QWidget(); t1 = QVBoxLayout(tab1)
        t1.setContentsMargins(20,20,20,20); t1.setSpacing(12)
        fstyle = f"QLineEdit {{ border:1px solid {C_BORDER}; border-radius:6px; padding:0 10px; background:white; font-size:10pt; }} QLineEdit:focus {{ border:2px solid {C_RED}; }}"
        form = QFormLayout(); form.setSpacing(12); form.setLabelAlignment(Qt.AlignRight)
        lbl_st = f"font-weight:600; color:{C_TEXT}; font-size:10pt;"

        self.name_e = QLineEdit(); self.name_e.setFixedHeight(38); self.name_e.setStyleSheet(fstyle)
        self.name_e.setPlaceholderText("e.g. PCB Assembly Rev3")
        self.dim_e  = QLineEdit(); self.dim_e.setFixedHeight(38);  self.dim_e.setStyleSheet(fstyle)
        self.dim_e.setPlaceholderText("e.g. 100 x 60 mm")

        col_row = QHBoxLayout()
        self.col_preview = QFrame(); self.col_preview.setFixedSize(38,38)
        self.col_preview.setStyleSheet("border-radius:6px; border:1px solid #ccc;")
        self._update_col_preview()
        col_btn = make_btn(tr("choose_color"),"#6C757D",small=True); col_btn.clicked.connect(self._pick_color)
        col_row.addWidget(self.col_preview); col_row.addWidget(col_btn); col_row.addStretch()

        img_row = QHBoxLayout()
        self.img_lbl = QLabel("No image"); self.img_lbl.setStyleSheet(f"color:{C_MUTED}; font-size:9pt;")
        img_btn = make_btn(tr("attach_image"),C_INFO,small=True); img_btn.clicked.connect(self._pick_image)
        self.img_rm = make_btn(tr("remove_image"),C_DANGER,small=True); self.img_rm.clicked.connect(self._remove_image)
        img_row.addWidget(self.img_lbl); img_row.addWidget(img_btn); img_row.addWidget(self.img_rm); img_row.addStretch()

        wi_row = QHBoxLayout()
        self.wi_lbl = QLabel("No file"); self.wi_lbl.setStyleSheet(f"color:{C_MUTED}; font-size:9pt;")
        wi_btn = make_btn(tr("attach_wi"),C_INFO,small=True); wi_btn.clicked.connect(self._pick_wi)
        self.wi_rm = make_btn(tr("remove_wi"),C_DANGER,small=True); self.wi_rm.clicked.connect(self._remove_wi)
        wi_row.addWidget(self.wi_lbl); wi_row.addWidget(wi_btn); wi_row.addWidget(self.wi_rm); wi_row.addStretch()

        def lbl(t): l=QLabel(t); l.setStyleSheet(lbl_st); return l
        form.addRow(lbl(tr("product_name")+" *:"), self.name_e)
        form.addRow(lbl(tr("label_dimensions")+":"), self.dim_e)
        form.addRow(lbl(tr("label_color")+":"), col_row)
        form.addRow(lbl(tr("reference_image")+":"), img_row)
        form.addRow(lbl(tr("work_instruction")+":"), wi_row)
        t1.addLayout(form); t1.addStretch()
        tabs.addTab(tab1, "📦  Basic Info")

        # ── TAB 2: Barcode Structure ────────────────────────────────────
        tab2 = QWidget(); t2 = QVBoxLayout(tab2)
        t2.setContentsMargins(20,16,20,16); t2.setSpacing(10)

        info_lbl = QLabel(
            "Define each barcode row scanned per label. "
            "Constant = exact match every time. "
            "Variable = fixed positions match, rest dynamic. "
            "Mark one Variable row as Serial Number to track quantity.")
        info_lbl.setWordWrap(True)
        info_lbl.setStyleSheet(f"background:#EAF4FB; color:{C_INFO}; border:1px solid #AED6F1; border-radius:6px; padding:10px; font-size:9pt;")
        t2.addWidget(info_lbl)

        add_row_btn = make_btn("＋  Add Barcode Row",C_NAVY)
        add_row_btn.clicked.connect(self._add_row_widget)
        t2.addWidget(add_row_btn)

        self._rows_scroll = QScrollArea(); self._rows_scroll.setWidgetResizable(True)
        self._rows_scroll.setFrameShape(QFrame.NoFrame)
        self._rows_container = QWidget()
        self._rows_layout = QVBoxLayout(self._rows_container)
        self._rows_layout.setSpacing(10); self._rows_layout.addStretch()
        self._rows_scroll.setWidget(self._rows_container)
        t2.addWidget(self._rows_scroll)
        tabs.addTab(tab2, "🔢  Barcode Structure")

        outer.addWidget(tabs)

        btns = QHBoxLayout()
        save = make_btn(tr("save"),C_RED); save.clicked.connect(self._save)
        canc = make_btn(tr("cancel"),"#6C757D"); canc.clicked.connect(self.reject)
        btns.addStretch(); btns.addWidget(canc); btns.addWidget(save)
        outer.addLayout(btns)

        if product:
            self.name_e.setText(product["name"])
            self.dim_e.setText(product.get("label_dimensions") or "")
            self._update_img_label(); self._update_wi_label()
            for row_data in db_get_barcode_rows(product["id"]):
                self._add_row_widget(row_data)

    def _add_row_widget(self, data: dict = None):
        num = len(self._row_widgets)+1
        w = BarcodeRowWidget(num, data)
        w.deleted.connect(self._remove_row_widget)
        self._rows_layout.insertWidget(self._rows_layout.count()-1, w)
        self._row_widgets.append(w)

    def _remove_row_widget(self, w):
        self._rows_layout.removeWidget(w); w.deleteLater(); self._row_widgets.remove(w)
        for i, rw in enumerate(self._row_widgets):
            rw.row_num = i+1; rw.num_lbl.setText(f"Row {i+1}")

    def _update_col_preview(self):
        col = self._label_col or "#FFFFFF"
        self.col_preview.setStyleSheet(f"border-radius:6px; border:1px solid #ccc; background:{col};")

    def _pick_color(self):
        c = QColorDialog.getColor(QColor(self._label_col or "#FFFFFF"),self,tr("choose_color"))
        if c.isValid(): self._label_col=c.name(); self._update_col_preview()

    def _pick_image(self):
        f,_ = QFileDialog.getOpenFileName(self,tr("reference_image"),"","Images (*.png *.jpg *.jpeg *.bmp)")
        if f:
            with open(f,"rb") as fh: self._img_data=base64.b64encode(fh.read()).decode()
            self._img_ext=Path(f).suffix.lower(); self._update_img_label()

    def _remove_image(self): self._img_data=None; self._img_ext=None; self._update_img_label()

    def _update_img_label(self):
        self.img_lbl.setText("Image attached ✓" if self._img_data else "No image")
        self.img_lbl.setStyleSheet(
            f"color:{C_SUCCESS}; font-size:9pt; font-weight:600;"
            if self._img_data else f"color:{C_MUTED}; font-size:9pt;")

    def _pick_wi(self):
        f,_ = QFileDialog.getOpenFileName(self,tr("work_instruction"),"","Documents (*.pdf *.png *.jpg *.docx)")
        if f:
            with open(f,"rb") as fh: self._wi_data=base64.b64encode(fh.read()).decode()
            self._wi_name=Path(f).name; self._update_wi_label()

    def _remove_wi(self): self._wi_data=None; self._wi_name=None; self._update_wi_label()

    def _update_wi_label(self):
        self.wi_lbl.setText(self._wi_name if self._wi_name else "No file")
        self.wi_lbl.setStyleSheet(
            f"color:{C_SUCCESS}; font-size:9pt; font-weight:600;"
            if self._wi_name else f"color:{C_MUTED}; font-size:9pt;")

    def _save(self):
        name = self.name_e.text().strip()
        if not name: _msg_box(self,"warn",tr("warning"),tr("required_fields")); return
        if not self._row_widgets:
            _msg_box(self,"warn",tr("warning"),"Please add at least one barcode row."); return
        for rw in self._row_widgets:
            err = rw.validate()
            if err: _msg_box(self,"warn",tr("warning"),err); return
        serial_rows = [rw for rw in self._row_widgets if rw.serial_cb.isChecked()]
        if len(serial_rows) > 1:
            _msg_box(self,"warn",tr("warning"),"Only one row can be the Serial Number row."); return
        label_d = self.dim_e.text().strip() or None
        if self.product:
            db_update_product(self.product["id"],name,label_d,self._label_col,
                              self._img_data,self._img_ext,self._wi_data,self._wi_name)
            prod_id = self.product["id"]
            _msg_box(self,"info",tr("success"),tr("product_updated"))
        else:
            prod_id = db_add_product(self.project_id,name,label_d,self._label_col,
                                     self._img_data,self._img_ext,self._wi_data,self._wi_name)
            _msg_box(self,"info",tr("success"),tr("product_added"))
        db_save_barcode_rows(prod_id,[rw.get_data() for rw in self._row_widgets])
        self.accept()


# ══════════════════════════════════════════════════════════════════════════════
#  OPERATORS PAGE  (req #3 — side-by-side list + add form)
# ══════════════════════════════════════════════════════════════════════════════
class OperatorsPage(QWidget):
    def __init__(self, operator_info: dict = None, parent=None):
        super().__init__(parent)
        self._op_info = operator_info
        self.setStyleSheet(f"background:{C_BG};")
        lay = QVBoxLayout(self); lay.setContentsMargins(20,16,20,20); lay.setSpacing(12)

        lay.addWidget(make_page_header("👥  User Management",
                                       "Add, edit, and manage system operators",
                                       operator_info))

        # ── Side-by-side layout (list left, form right)
        split = QHBoxLayout(); split.setSpacing(16)

        # LEFT: user list card
        left_card = make_card(); left_lay = QVBoxLayout(left_card)
        left_lay.setContentsMargins(0,0,0,0); left_lay.setSpacing(0)

        # List header
        list_hdr = QFrame(); list_hdr.setStyleSheet(f"background:{C_NAVY}; border-radius:8px 8px 0 0;")
        list_hdr.setFixedHeight(42)
        lh_lay = QHBoxLayout(list_hdr); lh_lay.setContentsMargins(16,0,16,0)
        list_title = QLabel("USER LIST")
        list_title.setStyleSheet("color:#90CAF9; font-weight:700; font-size:10pt; background:transparent;")
        lh_lay.addWidget(list_title); lh_lay.addStretch()
        self.edit_btn = make_btn("✎  Edit", C_INFO, small=True)
        self.del_btn  = make_btn("🗑  Delete", C_DANGER, small=True)
        self.edit_btn.clicked.connect(self._edit)
        self.del_btn.clicked.connect(self._delete)
        lh_lay.addWidget(self.edit_btn); lh_lay.addWidget(self.del_btn)
        left_lay.addWidget(list_hdr)

        self.table = make_table(["Full Name","Username","Role","Active"])
        self.table.setStyleSheet(self.table.styleSheet() + "border-radius:0 0 8px 8px; border-top:none;")
        left_lay.addWidget(self.table)
        split.addWidget(left_card, 3)

        # RIGHT: add/edit form card
        right_card = make_card(); right_lay = QVBoxLayout(right_card)
        right_lay.setContentsMargins(0,0,0,0); right_lay.setSpacing(0)

        form_hdr = QFrame()
        form_hdr.setStyleSheet(f"background:{C_SUCCESS}; border-radius:8px 8px 0 0;")
        form_hdr.setFixedHeight(42)
        fh_lay = QHBoxLayout(form_hdr); fh_lay.setContentsMargins(16,0,16,0)
        self._form_title_lbl = QLabel("Add User")
        self._form_title_lbl.setStyleSheet("color:white; font-weight:700; font-size:12pt; background:transparent;")
        fh_lay.addWidget(self._form_title_lbl)
        right_lay.addWidget(form_hdr)

        form_body = QWidget(); form_body.setStyleSheet(f"background:{C_CARD};")
        fb_lay = QVBoxLayout(form_body); fb_lay.setContentsMargins(20,16,20,16); fb_lay.setSpacing(10)

        fstyle = f"QLineEdit {{ border:1px solid {C_BORDER}; border-radius:6px; padding:0 12px; background:{C_BG}; font-size:10pt; color:{C_TEXT}; }} QLineEdit:focus {{ border:2px solid {C_SUCCESS}; background:white; }}"
        cbstyle = f"QComboBox {{ border:1px solid {C_BORDER}; border-radius:6px; padding:0 12px; background:{C_BG}; font-size:10pt; color:{C_TEXT}; }}"
        lbl_st = f"font-size:8pt; font-weight:700; color:{C_MUTED}; letter-spacing:1px;"

        def flbl(t): l=QLabel(t); l.setStyleSheet(lbl_st); return l

        fb_lay.addWidget(flbl("FULL NAME"))
        self.fn_e = QLineEdit(); self.fn_e.setFixedHeight(40); self.fn_e.setStyleSheet(fstyle); fb_lay.addWidget(self.fn_e)
        fb_lay.addWidget(flbl("USERNAME"))
        self.un_e = QLineEdit(); self.un_e.setFixedHeight(40); self.un_e.setStyleSheet(fstyle); fb_lay.addWidget(self.un_e)
        fb_lay.addWidget(flbl("ROLE"))
        self.role_cb = QComboBox(); self.role_cb.addItems(["OPERATOR","ADMIN"])
        self.role_cb.setFixedHeight(40); self.role_cb.setStyleSheet(cbstyle); fb_lay.addWidget(self.role_cb)
        self.active_cb2 = QCheckBox("  Active"); self.active_cb2.setChecked(True)
        self.active_cb2.setStyleSheet(f"color:{C_SUCCESS}; font-weight:700;"); fb_lay.addWidget(self.active_cb2)
        fb_lay.addWidget(flbl("PASSWORD  (blank = keep current)"))
        self.pw_e = QLineEdit(); self.pw_e.setEchoMode(QLineEdit.Password)
        self.pw_e.setFixedHeight(40); self.pw_e.setStyleSheet(fstyle); fb_lay.addWidget(self.pw_e)

        self._save_btn = QPushButton("Save"); self._save_btn.setFixedHeight(46)
        self._save_btn.setStyleSheet(f"""
            QPushButton {{ background:{C_SUCCESS}; color:white; border:none; border-radius:8px; font-size:13pt; font-weight:700; }}
            QPushButton:hover {{ background:#1e8449; }}
        """)
        self._save_btn.clicked.connect(self._form_save)
        fb_lay.addWidget(self._save_btn)

        clr_btn = QPushButton("Clear / New"); clr_btn.setFixedHeight(34)
        clr_btn.setStyleSheet(f"QPushButton {{ background:transparent; color:{C_MUTED}; border:none; font-size:10pt; }}")
        clr_btn.clicked.connect(self._clear_form)
        fb_lay.addWidget(clr_btn, alignment=Qt.AlignCenter)
        fb_lay.addStretch()

        right_lay.addWidget(form_body)
        split.addWidget(right_card, 2)
        lay.addLayout(split)

        self._editing_op = None
        self._all_rows = []
        self.refresh()

    def refresh(self):
        self._all_rows = db_get_operators(); self._populate(self._all_rows)

    def _populate(self, rows):
        self.table.setRowCount(0)
        for op in rows:
            r = self.table.rowCount(); self.table.insertRow(r)
            self.table.setItem(r,0,QTableWidgetItem(op["full_name"]))
            self.table.setItem(r,1,QTableWidgetItem(op["username"]))
            self.table.setItem(r,2,QTableWidgetItem(op["role"].upper()))
            s = QTableWidgetItem("Yes" if op["active"] else "No")
            s.setForeground(QColor(C_SUCCESS if op["active"] else C_DANGER))
            self.table.setItem(r,3,s)
        self.table.resizeColumnsToContents()

    def _selected_op(self):
        row = self.table.currentRow()
        if row<0: return None
        uname = self.table.item(row,1).text()
        return next((o for o in self._all_rows if o["username"]==uname), None)

    def _edit(self):
        op = self._selected_op()
        if not op: _msg_box(self,"warn",tr("warning"),"Select a user first."); return
        self._editing_op = op
        self.fn_e.setText(op["full_name"]); self.un_e.setText(op["username"])
        self.role_cb.setCurrentText(op["role"].upper())
        self.active_cb2.setChecked(bool(op["active"])); self.pw_e.clear()
        self._form_title_lbl.setText("Edit User")

    def _delete(self):
        op = self._selected_op()
        if not op: _msg_box(self,"warn",tr("warning"),"Select a user first."); return
        if op["username"]=="admin": _msg_box(self,"warn",tr("warning"),"Cannot delete default admin."); return
        if _msg_box(self,"q",tr("confirm_delete"),tr("confirm_delete"))==QMessageBox.Yes:
            db_delete_operator(op["id"])
            _msg_box(self,"info",tr("success"),tr("operator_deleted"))
            self.refresh(); self._clear_form()

    def _clear_form(self):
        self._editing_op = None
        for w in [self.fn_e,self.un_e,self.pw_e]: w.clear()
        self.role_cb.setCurrentIndex(0); self.active_cb2.setChecked(True)
        self._form_title_lbl.setText("Add User")

    def _form_save(self):
        name   = self.fn_e.text().strip()
        user   = self.un_e.text().strip()
        role   = self.role_cb.currentText().lower()
        active = int(self.active_cb2.isChecked())
        pw     = self.pw_e.text()
        if not name or not user: _msg_box(self,"warn",tr("warning"),tr("required_fields")); return
        if not self._editing_op and not pw:
            _msg_box(self,"warn",tr("warning"),"Password is required for new user."); return
        try:
            if self._editing_op:
                db_update_operator(self._editing_op["id"],user,name,role,active)
                if pw: db_change_password(self._editing_op["id"],pw)
                _msg_box(self,"info",tr("success"),tr("operator_updated"))
            else:
                db_add_operator(user,pw,name,role)
                _msg_box(self,"info",tr("success"),tr("operator_added"))
            self.refresh(); self._clear_form()
        except sqlite3.IntegrityError:
            _msg_box(self,"warn",tr("error"),f"Username '{user}' already exists.")


# ══════════════════════════════════════════════════════════════════════════════
#  PROJECTS PAGE
# ══════════════════════════════════════════════════════════════════════════════
class ProjectsPage(QWidget):
    project_selected = pyqtSignal(int, str)

    def __init__(self, operator_info: dict = None, parent=None):
        super().__init__(parent)
        self._op_info = operator_info
        self.setStyleSheet(f"background:{C_BG};")
        lay = QVBoxLayout(self); lay.setContentsMargins(20,16,20,20); lay.setSpacing(12)
        lay.addWidget(make_page_header("📁  Projects","Manage customer projects",operator_info))

        top = QHBoxLayout(); top.addStretch()
        self.add_btn  = make_btn("＋  "+tr("add"),C_RED)
        self.edit_btn = make_btn("✎  "+tr("edit"),C_INFO)
        self.del_btn  = make_btn("✕  "+tr("delete"),C_DANGER)
        self.exp_btn  = make_btn("📤  "+tr("export"),"#6C757D")
        self.imp_btn  = make_btn("📥  "+tr("import_btn"),"#6C757D")
        for b in [self.add_btn,self.edit_btn,self.del_btn,self.exp_btn,self.imp_btn]: top.addWidget(b)
        lay.addLayout(top)

        self.table = make_table(["ID","Project Name","Customer","Created"])
        lay.addWidget(self.table)

        self.add_btn.clicked.connect(self._add); self.edit_btn.clicked.connect(self._edit)
        self.del_btn.clicked.connect(self._delete); self.exp_btn.clicked.connect(self._export)
        self.imp_btn.clicked.connect(self._import); self.table.doubleClicked.connect(self._on_double_click)
        self.refresh()

    def refresh(self):
        projs = db_get_projects(active_only=False); self.table.setRowCount(0)
        for p in projs:
            r = self.table.rowCount(); self.table.insertRow(r)
            self.table.setItem(r,0,QTableWidgetItem(str(p["id"])))
            self.table.setItem(r,1,QTableWidgetItem(p["name"]))
            self.table.setItem(r,2,QTableWidgetItem(p["customer"]))
            self.table.setItem(r,3,QTableWidgetItem(p.get("created_at","")[:10]))
        self.table.resizeColumnsToContents()

    def _selected(self):
        row = self.table.currentRow()
        if row<0: return None
        return {"id":int(self.table.item(row,0).text()),"name":self.table.item(row,1).text(),
                "customer":self.table.item(row,2).text()}

    def _on_double_click(self):
        p = self._selected()
        if p: self.project_selected.emit(p["id"],p["name"])

    def _add(self):
        d = ProjectDialog(self)
        if d.exec_(): self.refresh()

    def _edit(self):
        p = self._selected()
        if not p: _msg_box(self,"warn",tr("warning"),"Select a project first."); return
        d = ProjectDialog(self,p)
        if d.exec_(): self.refresh()

    def _delete(self):
        p = self._selected()
        if not p: _msg_box(self,"warn",tr("warning"),"Select a project first."); return
        if _msg_box(self,"q",tr("confirm_delete"),tr("confirm_delete"))==QMessageBox.Yes:
            db_delete_project(p["id"])
            _msg_box(self,"info",tr("success"),tr("project_deleted")); self.refresh()

    def _export(self):
        p = self._selected()
        if not p: _msg_box(self,"warn",tr("warning"),"Select a project first."); return
        path,_ = QFileDialog.getSaveFileName(self,"Export Project",f"{p['name']}.json","JSON Files (*.json)")
        if path:
            with open(path,"w",encoding="utf-8") as f: json.dump(db_export_project(p["id"]),f,indent=2)
            _msg_box(self,"info",tr("success"),tr("export_ok"))

    def _import(self):
        path,_ = QFileDialog.getOpenFileName(self,"Import Project","","JSON Files (*.json)")
        if path:
            with open(path,"r",encoding="utf-8") as f: data=json.load(f)
            db_import_project(data)
            _msg_box(self,"info",tr("success"),tr("import_ok")); self.refresh()


# ══════════════════════════════════════════════════════════════════════════════
#  PRODUCTS PAGE
# ══════════════════════════════════════════════════════════════════════════════
class ProductsPage(QWidget):
    def __init__(self, operator_info: dict = None, parent=None):
        super().__init__(parent)
        self._op_info = operator_info
        self._current_proj_id = None
        self.setStyleSheet(f"background:{C_BG};")
        lay = QVBoxLayout(self); lay.setContentsMargins(20,16,20,20); lay.setSpacing(12)
        lay.addWidget(make_page_header("📦  Products","Configure barcode structure per product",operator_info))

        top = QHBoxLayout()
        # req #6 — project selector refresh button text visible: white text on dark bg
        self.proj_cb = QComboBox(); self.proj_cb.setFixedHeight(36)
        self.proj_cb.setStyleSheet(f"QComboBox {{ border:1px solid {C_BORDER}; border-radius:6px; padding:0 10px; background:white; min-width:220px; color:{C_TEXT}; font-size:10pt; }}")
        self.proj_cb.currentIndexChanged.connect(self._project_changed)
        # req #6 — refresh button with visible white text on red bg
        self.refresh_proj_btn = QPushButton("↻  Refresh")
        self.refresh_proj_btn.setFixedHeight(36)
        self.refresh_proj_btn.setStyleSheet(f"""
            QPushButton {{ background:{C_RED}; color:white; border:none; border-radius:6px;
                           padding:0 14px; font-weight:700; font-size:10pt; }}
            QPushButton:hover {{ background:{C_RED_DARK}; }}
        """)
        self.refresh_proj_btn.clicked.connect(self._load_projects)
        top.addWidget(QLabel("Project:")); top.addWidget(self.proj_cb); top.addWidget(self.refresh_proj_btn)
        top.addStretch()
        self.add_btn  = make_btn("＋  "+tr("add"),C_RED)
        self.edit_btn = make_btn("✎  "+tr("edit"),C_INFO)
        self.del_btn  = make_btn("✕  "+tr("delete"),C_DANGER)
        self.conf_btn = make_btn("⚙  "+tr("configure"),C_PURPLE)
        for b in [self.add_btn,self.edit_btn,self.del_btn,self.conf_btn]: top.addWidget(b)
        lay.addLayout(top)

        self.table = make_table(["ID","Product Name","Barcode Rows","Dimensions","Created"])
        lay.addWidget(self.table)

        self.add_btn.clicked.connect(self._add); self.edit_btn.clicked.connect(self._edit)
        self.del_btn.clicked.connect(self._delete); self.conf_btn.clicked.connect(self._edit)
        self._load_projects()

    def _load_projects(self):
        self.proj_cb.blockSignals(True); self.proj_cb.clear()
        self.proj_cb.addItem(tr("select_project"),None)
        for p in db_get_projects(): self.proj_cb.addItem(p["name"],p["id"])
        self.proj_cb.blockSignals(False)

    def select_project(self, pid, pname):
        self._current_proj_id = pid
        for i in range(self.proj_cb.count()):
            if self.proj_cb.itemData(i)==pid: self.proj_cb.setCurrentIndex(i); break
        self.refresh()

    def _project_changed(self, idx):
        self._current_proj_id = self.proj_cb.itemData(idx); self.refresh()

    def refresh(self):
        self.table.setRowCount(0)
        if not self._current_proj_id: return
        for p in db_get_products(self._current_proj_id, active_only=False):
            row_count = len(db_get_barcode_rows(p["id"]))
            r = self.table.rowCount(); self.table.insertRow(r)
            self.table.setItem(r,0,QTableWidgetItem(str(p["id"])))
            self.table.setItem(r,1,QTableWidgetItem(p["name"]))
            rc_item = QTableWidgetItem(str(row_count) if row_count else "⚠ None configured")
            rc_item.setForeground(QColor(C_SUCCESS if row_count else C_DANGER))
            self.table.setItem(r,2,rc_item)
            self.table.setItem(r,3,QTableWidgetItem(p.get("label_dimensions") or "—"))
            self.table.setItem(r,4,QTableWidgetItem(p.get("created_at","")[:10]))
        self.table.resizeColumnsToContents()

    def _selected(self):
        row = self.table.currentRow()
        if row<0: return None
        pid = int(self.table.item(row,0).text())
        prods = db_get_products(self._current_proj_id,active_only=False) if self._current_proj_id else []
        return next((p for p in prods if p["id"]==pid),None)

    def _add(self):
        if not self._current_proj_id: _msg_box(self,"warn",tr("warning"),tr("no_project")); return
        d = ProductDialog(self,project_id=self._current_proj_id)
        if d.exec_(): self.refresh()

    def _edit(self):
        p = self._selected()
        if not p: _msg_box(self,"warn",tr("warning"),"Select a product first."); return
        d = ProductDialog(self,product=p)
        if d.exec_(): self.refresh()

    def _delete(self):
        p = self._selected()
        if not p: _msg_box(self,"warn",tr("warning"),"Select a product first."); return
        if _msg_box(self,"q",tr("confirm_delete"),tr("confirm_delete"))==QMessageBox.Yes:
            db_delete_product(p["id"])
            _msg_box(self,"info",tr("success"),tr("product_deleted")); self.refresh()


# ══════════════════════════════════════════════════════════════════════════════
#  SCANNING PAGE
# ══════════════════════════════════════════════════════════════════════════════
class ScanningPage(QWidget):
    def __init__(self, operator: dict, parent=None):
        super().__init__(parent)
        self.operator = operator
        self._product = None
        self._barcode_rows = []
        self._step = 0
        self._first_scan_data = {}
        self._last_scan_data  = {}
        self._current_row_idx = 0
        self.setStyleSheet(f"background:{C_BG};")

        main = QHBoxLayout(self); main.setContentsMargins(16,16,16,16); main.setSpacing(14)

        # ── LEFT: selectors + master data ──────────────────────────────
        left = QVBoxLayout(); left.setSpacing(10)

        sel_card = make_card(); sl = QVBoxLayout(sel_card)
        sl.setContentsMargins(14,14,14,14); sl.setSpacing(8)
        self.proj_cb = QComboBox(); self._style_selector(self.proj_cb)
        self.proj_cb.currentIndexChanged.connect(self._proj_changed)
        self.prod_cb = QComboBox(); self._style_selector(self.prod_cb)
        self.prod_cb.currentIndexChanged.connect(self._prod_changed)

        self.sel_proj_chip = QLabel(""); self.sel_prod_chip = QLabel("")
        for chip in [self.sel_proj_chip,self.sel_prod_chip]:
            chip.setWordWrap(True)
            chip.setStyleSheet(f"background:{C_RED}; color:white; border-radius:6px; padding:5px 10px; font-weight:700; font-size:9pt;")
            chip.hide()

        sl.addWidget(QLabel("📁  " + tr("select_project"))); sl.addWidget(self.proj_cb); sl.addWidget(self.sel_proj_chip)
        sl.addWidget(QLabel("📦  " + tr("select_product"))); sl.addWidget(self.prod_cb); sl.addWidget(self.sel_prod_chip)
        left.addWidget(sel_card)

        # Master data card (req #11 — show row names AND content)
        self.master_card = make_card()
        mc = QVBoxLayout(self.master_card); mc.setContentsMargins(14,12,14,12); mc.setSpacing(6)
        mc_title = QLabel("📋  " + tr("master_data"))
        mc_title.setStyleSheet(f"font-weight:700; font-size:11pt; color:{C_TEXT}; border-bottom:1px solid {C_BORDER}; padding-bottom:4px;")
        mc.addWidget(mc_title)

        self.md_dims_lbl   = self._md_row("Dimensions:", "—")
        self.md_color_lbl  = self._md_row("Label Colour:", "—")
        for _, (lbl, val) in [("d",self.md_dims_lbl),("c",self.md_color_lbl)]:
            row = QHBoxLayout(); row.addWidget(lbl); row.addWidget(val,1); mc.addLayout(row)

        # req #11 — barcode rows section with name + constant value shown
        rows_lbl = QLabel("Barcode Rows:"); rows_lbl.setStyleSheet(f"color:{C_MUTED}; font-size:9pt; font-weight:600; border:none;")
        mc.addWidget(rows_lbl)
        self.md_rows_container = QWidget(); self.md_rows_container.setStyleSheet("background:transparent;")
        self.md_rows_vlay = QVBoxLayout(self.md_rows_container); self.md_rows_vlay.setSpacing(3); self.md_rows_vlay.setContentsMargins(0,0,0,0)
        mc.addWidget(self.md_rows_container)

        img_lbl_hdr = QLabel(f"🖼  {tr('reference_image')}")
        img_lbl_hdr.setStyleSheet(f"font-weight:600; font-size:9pt; color:{C_TEXT};")
        mc.addWidget(img_lbl_hdr)
        self.img_lbl = ClickableImageLabel(tr("zoom_hint"))
        self.img_lbl.setFixedHeight(180)
        self.img_lbl.setStyleSheet(f"color:{C_MUTED}; border:1px solid {C_BORDER}; border-radius:6px; background:#F7F8FA;")
        self.img_lbl.setText("No image"); self.img_lbl.clicked.connect(self._zoom_image)
        mc.addWidget(self.img_lbl)

        self.wi_btn = make_btn("📄  "+tr("open_wi"),C_INFO)
        self.wi_btn.clicked.connect(self._open_wi); self.wi_btn.setEnabled(False)
        mc.addWidget(self.wi_btn)
        left.addWidget(self.master_card); left.addStretch()

        # ── RIGHT: workflow ─────────────────────────────────────────────
        right = QVBoxLayout(); right.setSpacing(10)

        # Step banner
        self.step_banner = QFrame(); self.step_banner.setFixedHeight(52)
        self.step_banner.setStyleSheet(f"background:{C_NAVY}; border-radius:10px;")
        sb_lay = QHBoxLayout(self.step_banner); sb_lay.setContentsMargins(18,0,18,0)
        self.step_lbl = QLabel("Select a product to begin")
        self.step_lbl.setStyleSheet("color:white; font-size:12pt; font-weight:700; border:none;")
        sb_lay.addWidget(self.step_lbl); sb_lay.addStretch()
        self.step_num_lbl = QLabel("")
        self.step_num_lbl.setStyleSheet(f"color:{C_WARNING}; font-size:10pt; font-weight:700; border:none;")
        sb_lay.addWidget(self.step_num_lbl)
        right.addWidget(self.step_banner)

        # Row validation status panel
        self.rows_card = make_card()
        rc = QVBoxLayout(self.rows_card); rc.setContentsMargins(14,12,14,12); rc.setSpacing(6)
        rct = QLabel("🔢  Barcode Row Validation")
        rct.setStyleSheet(f"font-weight:700; font-size:10pt; color:{C_TEXT};")
        rc.addWidget(rct)
        self._row_status_labels = []
        self.rows_container = QWidget(); self.rows_vlay = QVBoxLayout(self.rows_container)
        self.rows_vlay.setSpacing(4); self.rows_vlay.setContentsMargins(0,0,0,0)
        rc.addWidget(self.rows_container)
        right.addWidget(self.rows_card)

        # Scan input card
        self.scan_card = make_card()
        sc = QVBoxLayout(self.scan_card); sc.setContentsMargins(18,14,18,14); sc.setSpacing(10)

        self.current_row_lbl = QLabel("—")
        self.current_row_lbl.setStyleSheet(f"font-size:11pt; font-weight:700; color:{C_NAVY};")
        sc.addWidget(self.current_row_lbl)

        self.scan_e = QLineEdit(); self.scan_e.setPlaceholderText("Scan or enter barcode here…")
        self.scan_e.setFixedHeight(52)
        self.scan_e.setStyleSheet(f"""
            QLineEdit {{ border:2px solid {C_BORDER}; border-radius:10px;
                         padding:0 16px; font-size:14pt; background:white; color:{C_TEXT}; }}
            QLineEdit:focus {{ border-color:{C_RED}; }}
        """)
        self.scan_e.returnPressed.connect(self._handle_scan)
        # Also accept Enter via textChanged to handle barcode scanners that send CR
        self.scan_e.installEventFilter(self)
        sc.addWidget(self.scan_e)

        self.result_lbl = QLabel("Awaiting scan…"); self.result_lbl.setFixedHeight(52)
        self.result_lbl.setAlignment(Qt.AlignCenter)
        self.result_lbl.setStyleSheet(f"border-radius:10px; font-size:13pt; font-weight:800; background:{C_BORDER}; color:{C_MUTED};")
        sc.addWidget(self.result_lbl)

        self.remarks_lbl = QLabel(tr("remarks")); self.remarks_lbl.setStyleSheet(f"color:{C_MUTED}; font-size:9pt;")
        self.remarks_e = QLineEdit(); self.remarks_e.setPlaceholderText(tr("remarks"))
        self.remarks_e.setFixedHeight(34)
        self.remarks_e.setStyleSheet(f"QLineEdit {{ border:1px solid {C_BORDER}; border-radius:6px; padding:0 10px; background:white; }}")
        sc.addWidget(self.remarks_lbl); sc.addWidget(self.remarks_e)

        btn_row = QHBoxLayout()
        self.print_done_btn = make_btn("🖨  "+tr("printing_done"),C_WARNING)
        self.print_done_btn.clicked.connect(self._mark_printing_done); self.print_done_btn.setVisible(False)
        self.new_session_btn = make_btn("🔄  "+tr("new_session"),C_SUCCESS)
        self.new_session_btn.clicked.connect(self._new_session); self.new_session_btn.setVisible(False)
        btn_row.addWidget(self.print_done_btn); btn_row.addWidget(self.new_session_btn)
        sc.addLayout(btn_row)
        right.addWidget(self.scan_card)

        # Summary card
        self.summary_card = make_card()
        sum_lay = QVBoxLayout(self.summary_card); sum_lay.setContentsMargins(16,12,16,12); sum_lay.setSpacing(4)
        sum_title = QLabel("📊  Session Summary"); sum_title.setStyleSheet(f"font-weight:700; font-size:11pt; color:{C_TEXT};")
        sum_lay.addWidget(sum_title)
        self.sum_qty_lbl    = QLabel(""); self.sum_qty_lbl.setStyleSheet(f"font-size:20pt; font-weight:900; color:{C_SUCCESS}; border:none;")
        self.sum_serial_lbl = QLabel(""); self.sum_serial_lbl.setStyleSheet(f"color:{C_MUTED}; font-size:10pt; border:none;")
        self.sum_op_lbl     = QLabel(""); self.sum_op_lbl.setStyleSheet(f"color:{C_TEXT}; font-size:9pt; border:none;")
        sum_lay.addWidget(self.sum_qty_lbl); sum_lay.addWidget(self.sum_serial_lbl); sum_lay.addWidget(self.sum_op_lbl)
        self.summary_card.setVisible(False)
        right.addWidget(self.summary_card)

        # Stats
        stats_row = QHBoxLayout(); stats_row.setSpacing(10)
        self.stat_sessions = self._stat_card("Sessions Today","0",C_INFO)
        self.stat_qty      = self._stat_card("Total Qty Today","0",C_SUCCESS)
        for w in [self.stat_sessions,self.stat_qty]: stats_row.addWidget(w)
        right.addLayout(stats_row)

        left_w = QWidget(); left_w.setLayout(left); left_w.setFixedWidth(320)
        right_w = QWidget(); right_w.setLayout(right)
        main.addWidget(left_w); main.addWidget(right_w,1)

        self._load_projects(); self._refresh_stats(); self._update_step_ui()

    def _style_selector(self, cb):
        cb.setFixedHeight(36)
        cb.setStyleSheet(f"QComboBox {{ border:1px solid {C_BORDER}; border-radius:8px; padding:0 10px; background:white; font-size:10pt; color:{C_TEXT}; }}")

    def _md_row(self, label, value):
        lbl = QLabel(label); lbl.setStyleSheet(f"color:{C_MUTED}; font-size:9pt; font-weight:600; border:none; min-width:90px;")
        val = QLabel(value); val.setStyleSheet(f"color:{C_TEXT}; font-size:9pt; font-weight:600; border:none;"); val.setWordWrap(True)
        return lbl, val

    def _stat_card(self, label, value, color):
        card = make_card(); lay = QVBoxLayout(card); lay.setContentsMargins(14,10,14,10); lay.setSpacing(2)
        v = QLabel(value); v.setAlignment(Qt.AlignCenter); v.setStyleSheet(f"font-size:20pt; font-weight:800; color:{color};")
        l = QLabel(label); l.setAlignment(Qt.AlignCenter); l.setStyleSheet(f"font-size:9pt; color:{C_MUTED};")
        lay.addWidget(v); lay.addWidget(l); card._value_lbl = v; return card

    def _load_projects(self):
        self.proj_cb.blockSignals(True); self.proj_cb.clear()
        self.proj_cb.addItem(tr("select_project"),None)
        for p in db_get_projects(): self.proj_cb.addItem(p["name"],p["id"])
        self.proj_cb.blockSignals(False)

    def _proj_changed(self, idx):
        pid = self.proj_cb.itemData(idx); name = self.proj_cb.currentText()
        self.prod_cb.blockSignals(True); self.prod_cb.clear()
        self.prod_cb.addItem(tr("select_product"),None)
        if pid:
            for p in db_get_products(pid): self.prod_cb.addItem(p["name"],p["id"])
            self.sel_proj_chip.setText(f"📁  {name}"); self.sel_proj_chip.show()
        else: self.sel_proj_chip.hide()
        self.prod_cb.blockSignals(False)
        self._product = None; self._clear_master(); self._new_session()

    def _prod_changed(self, idx):
        prod_id = self.prod_cb.itemData(idx)
        if not prod_id: self._product=None; self.sel_prod_chip.hide(); self._clear_master(); self._new_session(); return
        proj_id = self.proj_cb.itemData(self.proj_cb.currentIndex())
        products = db_get_products(proj_id,active_only=False)
        self._product = next((p for p in products if p["id"]==prod_id),None)
        if self._product:
            self._barcode_rows = db_get_barcode_rows(prod_id)
            self.sel_prod_chip.setText(f"📦  {self._product['name']}"); self.sel_prod_chip.show()
            self._update_master(); self._build_row_status_ui(); self._new_session()
            self.scan_e.setFocus()

    def _clear_master(self):
        self.md_dims_lbl[1].setText("—"); self.md_color_lbl[1].setText("—")
        while self.md_rows_vlay.count():
            item = self.md_rows_vlay.takeAt(0)
            if item.widget(): item.widget().deleteLater()
        self.img_lbl.setText("No image"); self.img_lbl.setPixmap(QPixmap())
        self.img_lbl.setStyleSheet(f"color:{C_MUTED}; border:1px solid {C_BORDER}; border-radius:6px; background:#F7F8FA;")
        self.wi_btn.setEnabled(False)

    def _update_master(self):
        p = self._product
        self.md_dims_lbl[1].setText(p.get("label_dimensions") or "—")
        col = p.get("label_color")
        if col:
            bg = QColor(col); lum = 0.299*bg.red()+0.587*bg.green()+0.114*bg.blue()
            fg = "black" if lum>128 else "white"
            self.md_color_lbl[1].setText(col)
            self.md_color_lbl[1].setStyleSheet(f"background:{col}; color:{fg}; padding:1px 8px; border-radius:4px; font-weight:700; font-size:9pt;")
        else: self.md_color_lbl[1].setText("—"); self.md_color_lbl[1].setStyleSheet(f"color:{C_TEXT}; font-size:9pt; font-weight:600; border:none;")

        # Fix 8 — master data: show only row name + essential value, no internal config details
        while self.md_rows_vlay.count():
            item = self.md_rows_vlay.takeAt(0)
            if item.widget(): item.widget().deleteLater()
        for row_def in self._barcode_rows:
            rf = QFrame(); rf.setStyleSheet(f"background:#F0F4FF; border:1px solid {C_BORDER}; border-radius:5px;")
            rl = QHBoxLayout(rf); rl.setContentsMargins(10,6,10,6); rl.setSpacing(8)
            name_lbl = QLabel(row_def['row_name'])
            name_lbl.setStyleSheet(f"font-weight:700; color:{C_NAVY}; font-size:9pt; border:none; min-width:80px;")
            rl.addWidget(name_lbl)
            btype = row_def.get("barcode_type","constant")
            if btype == "constant":
                cv = row_def.get("constant_value") or "—"
                val_lbl = QLabel(cv)
                val_lbl.setStyleSheet(f"color:{C_SUCCESS}; font-size:9pt; font-weight:600; border:none;")
            else:
                # Variable — just show it's variable and serial badge if applicable
                val_text = "Variable"
                if row_def.get("is_serial_row"): val_text = "Variable  🔢 Serial"
                val_lbl = QLabel(val_text)
                val_lbl.setStyleSheet(f"color:{C_INFO}; font-size:9pt; font-weight:600; border:none;")
            rl.addWidget(val_lbl, 1)
            self.md_rows_vlay.addWidget(rf)

        # Fix 8 — larger reference image
        if p.get("ref_image_data"):
            raw = base64.b64decode(p["ref_image_data"]); pix = QPixmap(); pix.loadFromData(raw)
            self.img_lbl.setPixmap(pix.scaled(320, 180, Qt.KeepAspectRatio, Qt.SmoothTransformation))
            self.img_lbl.setStyleSheet(f"border:1px solid {C_BORDER}; border-radius:6px; background:#F7F8FA;")
        else:
            self.img_lbl.setText("No image attached"); self.img_lbl.setPixmap(QPixmap())
            self.img_lbl.setStyleSheet(f"color:{C_MUTED}; border:1px solid {C_BORDER}; border-radius:6px; background:#F7F8FA;")
        self.wi_btn.setEnabled(bool(p.get("wi_data")))

    def _build_row_status_ui(self):
        while self.rows_vlay.count():
            item = self.rows_vlay.takeAt(0)
            if item.widget(): item.widget().deleteLater()
        self._row_status_labels = []
        for row_def in self._barcode_rows:
            row_w = QFrame()
            row_w.setStyleSheet(f"background:#F7F9FC; border:1px solid {C_BORDER}; border-radius:5px;")
            rl = QHBoxLayout(row_w); rl.setContentsMargins(10,5,10,5)
            name_lbl = QLabel(f"{row_def['row_name']}")
            name_lbl.setStyleSheet(f"font-weight:700; color:{C_TEXT}; border:none; font-size:10pt;")
            rl.addWidget(name_lbl)
            t_lbl = QLabel(f"[{row_def['barcode_type'].upper()}]")
            t_lbl.setStyleSheet(f"color:{C_INFO}; font-size:8pt; border:none;")
            rl.addWidget(t_lbl)
            if row_def.get("is_serial_row"):
                ser = QLabel("🔢"); ser.setStyleSheet("border:none;"); rl.addWidget(ser)
            rl.addStretch()
            st_lbl = QLabel("⬜")
            st_lbl.setStyleSheet(f"color:{C_MUTED}; font-size:10pt; border:none;")
            rl.addWidget(st_lbl)
            self.rows_vlay.addWidget(row_w)
            self._row_status_labels.append(st_lbl)

    def _set_row_status(self, idx, ok, text=""):
        if idx>=len(self._row_status_labels): return
        lbl = self._row_status_labels[idx]
        if ok: lbl.setText("✅"); lbl.setStyleSheet(f"color:{C_SUCCESS}; font-size:10pt; border:none;")
        else: lbl.setText("❌"); lbl.setStyleSheet(f"color:{C_DANGER}; font-size:10pt; border:none;")

    def _reset_row_statuses(self):
        for lbl in self._row_status_labels:
            lbl.setText("⬜"); lbl.setStyleSheet(f"color:{C_MUTED}; font-size:10pt; border:none;")

    def _new_session(self):
        self._step = 0 if not self._product else 1
        self._first_scan_data={}; self._last_scan_data={}; self._current_row_idx=0
        self.summary_card.setVisible(False); self._reset_row_statuses(); self._update_step_ui()

    def _update_step_ui(self):
        has_product = bool(self._product and self._barcode_rows)
        has_no_rows = bool(self._product and not self._barcode_rows)
        self.scan_e.setEnabled(False)
        self.remarks_lbl.setVisible(False); self.remarks_e.setVisible(False)
        self.print_done_btn.setVisible(False); self.new_session_btn.setVisible(False)

        if not self._product:
            self._set_step_banner("Select a product to begin",C_NAVY); self.step_num_lbl.setText("")
            self.current_row_lbl.setText("—"); self._set_result("Awaiting product selection…",C_BORDER,C_MUTED); return

        if has_no_rows:
            self._set_step_banner("⚠ No barcode rows configured",C_DANGER); self.step_num_lbl.setText("")
            self.current_row_lbl.setText("Go to Products → Edit → Barcode Structure tab to configure.")
            self._set_result("Not configured",C_DANGER,"white"); return

        total = len(self._barcode_rows)
        if self._step == 1:
            self._set_step_banner(tr("scan_first_label"),C_INFO); self.step_num_lbl.setText("STEP 1 of 3")
            idx = self._current_row_idx
            if idx<total: self.current_row_lbl.setText(f"Scan Row {idx+1}: {self._barcode_rows[idx]['row_name']}")
            self.scan_e.setEnabled(True); self._set_result("Scan the FIRST label…",C_INFO,"white")
        elif self._step == 2:
            self._set_step_banner(tr("start_printing"),C_WARNING); self.step_num_lbl.setText("STEP 2 of 3")
            self.current_row_lbl.setText("Printing in progress… click button when done.")
            self.print_done_btn.setVisible(True); self._set_result("⏳  Printing in progress…",C_WARNING,"white")
        elif self._step == 3:
            self._set_step_banner(tr("scan_last_label"),C_PURPLE); self.step_num_lbl.setText("STEP 3 of 3")
            self._reset_row_statuses()
            idx = self._current_row_idx
            if idx<total: self.current_row_lbl.setText(f"Scan Row {idx+1}: {self._barcode_rows[idx]['row_name']}")
            self.scan_e.setEnabled(True); self.remarks_lbl.setVisible(True); self.remarks_e.setVisible(True)
            self._set_result("Scan the LAST label…",C_PURPLE,"white")
        elif self._step == 4:
            self._set_step_banner("✅  "+tr("session_complete"),C_SUCCESS); self.step_num_lbl.setText("DONE")
            self.current_row_lbl.setText("Session logged successfully.")
            self.new_session_btn.setVisible(True); self._set_result("✅  SESSION COMPLETE",C_SUCCESS,"white")
            self.summary_card.setVisible(True)

    def _set_step_banner(self, text, color):
        self.step_lbl.setText(text)
        self.step_banner.setStyleSheet(f"background:{color}; border-radius:10px;")

    def _set_result(self, text, bg, fg):
        self.result_lbl.setText(text)
        self.result_lbl.setStyleSheet(f"border-radius:10px; font-size:12pt; font-weight:800; background:{bg}; color:{fg};")

    def _handle_scan(self):
        scanned = self.scan_e.text().strip()
        if not scanned: return
        self.scan_e.clear()
        if self._step==1: self._process_scan_for_label(scanned,is_first=True)
        elif self._step==3: self._process_scan_for_label(scanned,is_first=False)

    def _process_scan_for_label(self, scanned, is_first):
        rows = self._barcode_rows; idx = self._current_row_idx
        if idx>=len(rows): return
        row_def = rows[idx]; ok, msg = validate_row(scanned, row_def)
        self._set_row_status(idx, ok, msg)
        if not ok:
            self._set_result(f"❌  {msg}", C_DANGER, "white")
            QTimer.singleShot(3000, self._reset_scan_result); self.scan_e.setFocus(); return
        store = self._first_scan_data if is_first else self._last_scan_data
        store[row_def["row_name"]] = scanned
        self._set_result(f"✅  Row {idx+1} OK — {row_def['row_name']}", C_SUCCESS, "white")
        self._current_row_idx += 1
        if self._current_row_idx >= len(rows):
            if is_first:
                # req #12 — show first serial popup before going to printing step
                self._show_first_serial_popup()
            else:
                self._complete_session()
        else:
            next_name = rows[self._current_row_idx]["row_name"]
            QTimer.singleShot(400, lambda: self._advance_row_prompt(next_name))
        self.scan_e.setFocus()

    def _show_first_serial_popup(self):
        """req #12 — popup after first label showing first serial before printing."""
        first_serial = None
        for row_def in self._barcode_rows:
            if row_def.get("is_serial_row"):
                val = self._first_scan_data.get(row_def["row_name"],"")
                first_serial = extract_serial(val, row_def)
                break
        msg = "✅  First label scan complete!\n\n"
        if first_serial:
            msg += f"First Serial Number:  {first_serial}\n\n"
        msg += "All rows validated successfully.\nNow start the printing process, then click Mark Printing Done."
        dlg = QMessageBox(self); dlg.setWindowTitle("First Label Verified")
        dlg.setText(msg); dlg.setIcon(QMessageBox.Information)
        dlg.setStandardButtons(QMessageBox.Ok)
        dlg.setStyleSheet(f"""
            QMessageBox {{ background:{C_CARD}; }}
            QLabel {{ color:{C_TEXT}; font-size:11pt; }}
            QPushButton {{
                background:{C_SUCCESS}; color:white; border:none;
                border-radius:6px; padding:8px 28px; font-weight:700; font-size:11pt; min-width:100px;
            }}
            QPushButton:hover {{ background:#1e8449; }}
        """)
        dlg.exec_()
        self._step = 2; self._current_row_idx = 0
        QTimer.singleShot(100, self._update_step_ui)

    def _advance_row_prompt(self, row_name):
        idx = self._current_row_idx
        self.current_row_lbl.setText(f"Scan Row {idx+1}: {row_name}")
        color = C_INFO if self._step==1 else C_PURPLE
        self._set_result(f"Scan Row {idx+1}: {row_name}", color, "white")

    def _reset_scan_result(self):
        idx = self._current_row_idx
        if idx < len(self._barcode_rows):
            self._set_result(f"Re-scan Row {idx+1}: {self._barcode_rows[idx]['row_name']}", C_WARNING, "white")

    def _mark_printing_done(self):
        self._step=3; self._current_row_idx=0; self._update_step_ui(); self.scan_e.setFocus()

    def _complete_session(self):
        first_serial=None; last_serial=None; quantity=None
        for row_def in self._barcode_rows:
            if row_def.get("is_serial_row"):
                row_name = row_def["row_name"]
                first_val = self._first_scan_data.get(row_name,"")
                last_val  = self._last_scan_data.get(row_name,"")
                first_serial = extract_serial(first_val,row_def)
                last_serial  = extract_serial(last_val,row_def)
                if first_serial and last_serial: quantity=calc_quantity(first_serial,last_serial)
                break
        remarks = self.remarks_e.text().strip() or None
        db_add_session(self.operator["id"],
                       self.proj_cb.itemData(self.proj_cb.currentIndex()),
                       self._product["id"],
                       self._first_scan_data, self._last_scan_data,
                       first_serial, last_serial, quantity, remarks)
        qty_text = str(quantity) if quantity is not None else "N/A"
        self.sum_qty_lbl.setText(f"Quantity: {qty_text}")
        if first_serial and last_serial: self.sum_serial_lbl.setText(f"Serial: {first_serial}  →  {last_serial}")
        else: self.sum_serial_lbl.setText("Serial: Not tracked")
        self.sum_op_lbl.setText(f"Operator: {self.operator['full_name']}  ·  {_now()}")
        self._step=4; self._refresh_stats(); self._update_step_ui(); self.remarks_e.clear()

    def _zoom_image(self):
        if not self._product or not self._product.get("ref_image_data"): return
        ZoomImageDialog(self._product["ref_image_data"],self._product.get("ref_image_ext",""),self).exec_()

    def _open_wi(self):
        if not self._product or not self._product.get("wi_data"):
            _msg_box(self,"info",tr("warning"),tr("no_wi")); return
        raw = base64.b64decode(self._product["wi_data"]); name = self._product.get("wi_name","wi.pdf")
        tmp = os.path.join(tempfile.gettempdir(),name)
        with open(tmp,"wb") as f: f.write(raw)
        if sys.platform=="win32": os.startfile(tmp)
        elif sys.platform=="darwin": subprocess.run(["open",tmp])
        else: subprocess.run(["xdg-open",tmp])

    def _refresh_stats(self):
        t,q = db_today_stats()
        self.stat_sessions._value_lbl.setText(str(t)); self.stat_qty._value_lbl.setText(str(q))

    def eventFilter(self, obj, event):
        """Catch Enter/Return in the scan field even when triggered by barcode scanners."""
        from PyQt5.QtCore import QEvent
        if obj is self.scan_e and event.type() == QEvent.KeyPress:
            from PyQt5.QtGui import QKeyEvent
            if event.key() in (Qt.Key_Return, Qt.Key_Enter):
                self._handle_scan()
                return True
        return super().eventFilter(obj, event)

    def refresh(self): self._load_projects(); self._refresh_stats()


# ══════════════════════════════════════════════════════════════════════════════
#  LOGS PAGE
# ══════════════════════════════════════════════════════════════════════════════
class LogsPage(QWidget):
    def __init__(self, operator_info: dict = None, parent=None):
        super().__init__(parent)
        self._op_info = operator_info
        self.setStyleSheet(f"background:{C_BG};")
        lay = QVBoxLayout(self); lay.setContentsMargins(20,16,20,20); lay.setSpacing(12)
        lay.addWidget(make_page_header("📊  Scan Logs","Complete traceability — all sessions with serial & quantity",operator_info))

        top = QHBoxLayout(); top.addStretch()
        export_btn  = make_btn("📤  "+tr("export_logs"),"#6C757D"); export_btn.clicked.connect(self._export_csv)
        refresh_btn = make_btn("↻  "+tr("refresh"),C_INFO); refresh_btn.clicked.connect(self.refresh)
        top.addWidget(export_btn); top.addWidget(refresh_btn); lay.addLayout(top)

        filter_card = make_card()
        fl_outer = QVBoxLayout(filter_card)
        fl_outer.setContentsMargins(14,12,14,12); fl_outer.setSpacing(8)

        # Row 1: Project + Product dropdowns
        row1 = QHBoxLayout(); row1.setSpacing(10)
        cb_style = f"""QComboBox {{
            border:1px solid {C_BORDER}; border-radius:6px; padding:0 10px;
            background:white; min-width:160px; color:{C_TEXT}; font-size:10pt; height:32px;
        }}"""

        row1.addWidget(QLabel("Project:"))
        self.proj_filter = QComboBox(); self.proj_filter.setFixedHeight(32)
        self.proj_filter.setStyleSheet(cb_style)
        self.proj_filter.addItem("All Projects", None)
        for p in db_get_projects(active_only=False): self.proj_filter.addItem(p["name"], p["id"])
        self.proj_filter.currentIndexChanged.connect(self._on_proj_filter_changed)
        row1.addWidget(self.proj_filter)

        row1.addWidget(QLabel("Product:"))
        self.prod_filter = QComboBox(); self.prod_filter.setFixedHeight(32)
        self.prod_filter.setStyleSheet(cb_style)
        self.prod_filter.addItem("All Products", None)
        row1.addWidget(self.prod_filter)
        row1.addStretch()
        fl_outer.addLayout(row1)

        # Row 2: Date range + search + buttons
        row2 = QHBoxLayout(); row2.setSpacing(10)
        date_style = f"""QLineEdit {{
            border:1px solid {C_BORDER}; border-radius:6px; padding:0 10px;
            background:white; color:{C_TEXT}; font-size:10pt;
        }}"""

        row2.addWidget(QLabel("From:"))
        self.from_date_e = QLineEdit(); self.from_date_e.setFixedHeight(32)
        self.from_date_e.setFixedWidth(110)
        self.from_date_e.setPlaceholderText("YYYY-MM-DD")
        self.from_date_e.setStyleSheet(date_style)
        # Default: first day of current month
        today = datetime.date.today()
        self.from_date_e.setText(today.replace(day=1).strftime("%Y-%m-%d"))
        row2.addWidget(self.from_date_e)

        row2.addWidget(QLabel("To:"))
        self.to_date_e = QLineEdit(); self.to_date_e.setFixedHeight(32)
        self.to_date_e.setFixedWidth(110)
        self.to_date_e.setPlaceholderText("YYYY-MM-DD")
        self.to_date_e.setStyleSheet(date_style)
        self.to_date_e.setText(today.strftime("%Y-%m-%d"))
        row2.addWidget(self.to_date_e)

        self.search_e = QLineEdit(); self.search_e.setPlaceholderText("Search barcode / operator…")
        self.search_e.setFixedHeight(32)
        self.search_e.setStyleSheet(date_style)
        row2.addWidget(self.search_e, 1)

        apply_btn = make_btn("🔍  Apply", C_RED, small=True)
        apply_btn.clicked.connect(self.refresh)
        reset_btn = make_btn("✕  Reset", "#6C757D", small=True)
        reset_btn.clicked.connect(self._reset_filter)
        row2.addWidget(apply_btn); row2.addWidget(reset_btn)
        fl_outer.addLayout(row2)
        lay.addWidget(filter_card)

        self.summary_lbl = QLabel(""); self.summary_lbl.setStyleSheet(f"color:{C_MUTED}; font-size:9pt;")
        lay.addWidget(self.summary_lbl)

        cols = ["Time","Operator","Project","Product","First Barcode(s)","Last Barcode(s)","1st Serial","Last Serial","Qty","Remarks"]
        self.table = make_table(cols); lay.addWidget(self.table)
        self._sessions = []; self.refresh()

    def _on_proj_filter_changed(self, idx):
        """When project changes, reload product dropdown."""
        self.prod_filter.blockSignals(True)
        self.prod_filter.clear()
        self.prod_filter.addItem("All Products", None)
        pid = self.proj_filter.itemData(idx)
        if pid:
            for p in db_get_products(pid, active_only=False):
                self.prod_filter.addItem(p["name"], p["id"])
        self.prod_filter.blockSignals(False)

    def refresh(self):
        pid    = self.proj_filter.itemData(self.proj_filter.currentIndex())
        prod_id = self.prod_filter.itemData(self.prod_filter.currentIndex())
        from_d = self.from_date_e.text().strip() or None
        to_d   = self.to_date_e.text().strip() or None
        search = self.search_e.text().strip().lower()

        # Validate date format
        for label, val in [("From date", from_d), ("To date", to_d)]:
            if val:
                try:
                    datetime.datetime.strptime(val, "%Y-%m-%d")
                except ValueError:
                    _msg_box(self, "warn", "Date Format Error",
                             f"{label} must be in YYYY-MM-DD format (e.g. 2026-04-20).")
                    return

        self._sessions = db_get_sessions(
            project_id=pid, product_id=prod_id,
            from_date=from_d, to_date=to_d, limit=2000)

        if search:
            def matches(s):
                first = json.loads(s["first_scan_data"]) if s.get("first_scan_data") else {}
                last  = json.loads(s["last_scan_data"])  if s.get("last_scan_data")  else {}
                vals  = " ".join(list(first.values()) + list(last.values())).lower()
                return (search in vals
                        or search in (s.get("op_name") or "").lower()
                        or search in (s.get("prod_name") or "").lower()
                        or search in (s.get("first_serial") or "").lower()
                        or search in (s.get("last_serial") or "").lower())
            self._sessions = [s for s in self._sessions if matches(s)]

        self.table.setRowCount(0)
        total_qty = sum((s.get("quantity") or 0) for s in self._sessions)
        self.summary_lbl.setText(
            f"{len(self._sessions)} sessions  |  Total Qty: {total_qty}  |  "
            f"Period: {from_d or 'All'} → {to_d or 'All'}")

        for s in self._sessions:
            r = self.table.rowCount(); self.table.insertRow(r)
            first_data = json.loads(s["first_scan_data"]) if s.get("first_scan_data") else {}
            last_data  = json.loads(s["last_scan_data"])  if s.get("last_scan_data")  else {}
            first_str = " | ".join(f"{k}: {v}" for k, v in first_data.items())
            last_str  = " | ".join(f"{k}: {v}" for k, v in last_data.items())
            self.table.setItem(r, 0, QTableWidgetItem(s.get("started_at", "")[:16]))
            self.table.setItem(r, 1, QTableWidgetItem(s.get("op_name", "—")))
            self.table.setItem(r, 2, QTableWidgetItem(s.get("proj_name", "—")))
            self.table.setItem(r, 3, QTableWidgetItem(s.get("prod_name", "—")))
            self.table.setItem(r, 4, QTableWidgetItem(first_str))
            self.table.setItem(r, 5, QTableWidgetItem(last_str))
            self.table.setItem(r, 6, QTableWidgetItem(s.get("first_serial") or "—"))
            self.table.setItem(r, 7, QTableWidgetItem(s.get("last_serial") or "—"))
            q = QTableWidgetItem(str(s["quantity"]) if s.get("quantity") is not None else "—")
            q.setTextAlignment(Qt.AlignCenter)
            if s.get("quantity"): q.setForeground(QColor(C_SUCCESS))
            self.table.setItem(r, 8, q)
            self.table.setItem(r, 9, QTableWidgetItem(s.get("remarks") or ""))
        self.table.resizeColumnsToContents()

    def _reset_filter(self):
        self.proj_filter.setCurrentIndex(0)
        self.prod_filter.clear()
        self.prod_filter.addItem("All Products", None)
        self.search_e.clear()
        today = datetime.date.today()
        self.from_date_e.setText(today.replace(day=1).strftime("%Y-%m-%d"))
        self.to_date_e.setText(today.strftime("%Y-%m-%d"))
        self.refresh()

    def _export_csv(self):
        if not self._sessions: _msg_box(self,"info",tr("warning"),tr("no_records")); return
        path,_ = QFileDialog.getSaveFileName(self,tr("export_logs"),
                    f"kaynes_sessions_{datetime.date.today()}.csv","CSV Files (*.csv)")
        if path:
            with open(path,"w",newline="",encoding="utf-8") as f:
                w = csv.writer(f)
                w.writerow(["Time","Operator","Project","Product","First Scan","Last Scan",
                             "First Serial","Last Serial","Quantity","Remarks","Status"])
                for s in self._sessions:
                    fd = json.loads(s["first_scan_data"]) if s.get("first_scan_data") else {}
                    ld = json.loads(s["last_scan_data"])  if s.get("last_scan_data")  else {}
                    w.writerow([s.get("started_at",""),s.get("op_name",""),s.get("proj_name",""),
                                 s.get("prod_name",""),
                                 " | ".join(f"{k}:{v}" for k,v in fd.items()),
                                 " | ".join(f"{k}:{v}" for k,v in ld.items()),
                                 s.get("first_serial",""),s.get("last_serial",""),
                                 s.get("quantity",""),s.get("remarks",""),s.get("status","")])
            _msg_box(self,"info",tr("success"),tr("export_ok"))


# ══════════════════════════════════════════════════════════════════════════════
#  ABOUT DEVELOPER PAGE  (req #2)
# ══════════════════════════════════════════════════════════════════════════════
class AboutPage(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setStyleSheet(f"background:{C_BG};")
        lay = QVBoxLayout(self); lay.setContentsMargins(20,16,20,20); lay.setSpacing(0)

        # Hero card
        hero = QFrame()
        hero.setStyleSheet(f"""
            QFrame {{
                background: qlineargradient(x1:0,y1:0,x2:1,y2:1,
                    stop:0 {C_NAVY}, stop:0.5 #2C3E50, stop:1 {C_RED_DARK});
                border-radius:12px;
            }}
        """)
        hi = QVBoxLayout(hero); hi.setContentsMargins(0,0,0,0)
        # Top accent bar
        acc = QFrame(); acc.setFixedHeight(5)
        acc.setStyleSheet(f"background:{C_RED}; border-radius:12px 12px 0 0;"); hi.addWidget(acc)
        hi_inner = QHBoxLayout(); hi_inner.setContentsMargins(28,22,28,22); hi_inner.setSpacing(20)

        # Left: name + stats
        left_v = QVBoxLayout(); left_v.setSpacing(8)
        name_lbl = QLabel("Shrinidhi S")
        name_lbl.setStyleSheet("color:white; font-size:28pt; font-weight:900; background:transparent;")
        left_v.addWidget(name_lbl)

        role_pill = QFrame(); role_pill.setStyleSheet(f"background:{C_RED}; border-radius:6px;")
        role_lay = QHBoxLayout(role_pill); role_lay.setContentsMargins(12,5,12,5)
        role_lbl = QLabel("Quality Assurance Executive")
        role_lbl.setStyleSheet("color:white; font-weight:700; font-size:10pt; background:transparent;")
        role_lay.addWidget(role_lbl)
        left_v.addWidget(role_pill, alignment=Qt.AlignLeft)

        co_lbl = QLabel("Kaynes Electronics  ·  QA / Production Engineering")
        co_lbl.setStyleSheet("color:rgba(255,255,255,0.65); font-size:9pt; background:transparent;")
        left_v.addWidget(co_lbl)

        # Stats pills
        stats_h = QHBoxLayout(); stats_h.setSpacing(10)
        def stat_pill(num, lbl_t, color):
            p = QFrame(); p.setStyleSheet(f"background:rgba(255,255,255,0.08); border-radius:8px;")
            pl = QVBoxLayout(p); pl.setContentsMargins(16,10,16,10); pl.setSpacing(1)
            nl = QLabel(num); nl.setStyleSheet(f"font-size:18pt; font-weight:900; color:{color}; background:transparent;"); nl.setAlignment(Qt.AlignCenter)
            ll = QLabel(lbl_t); ll.setStyleSheet("font-size:8pt; color:rgba(255,255,255,0.6); background:transparent;"); ll.setAlignment(Qt.AlignCenter)
            pl.addWidget(nl); pl.addWidget(ll); stats_h.addWidget(p)
        stat_pill("2+","Years Exp",C_WARNING)
        stat_pill("30%","Error Reduction",C_SUCCESS)
        stat_pill("4","Projects Built",C_INFO)
        stat_pill("0","Customer Escapes","#FF6B6B")
        left_v.addLayout(stats_h)
        hi_inner.addLayout(left_v,1)

        # Right: logo
        logo_lbl = QLabel(); logo_lbl.setPixmap(make_logo_pixmap(200,60))
        hi_inner.addWidget(logo_lbl, alignment=Qt.AlignCenter)
        hi.addLayout(hi_inner)
        lay.addWidget(hero)
        lay.addSpacing(16)

        scroll = QScrollArea(); scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.NoFrame); scroll.setStyleSheet("background:transparent;")
        content = QWidget(); content.setStyleSheet(f"background:{C_BG};")
        cl = QVBoxLayout(content); cl.setSpacing(14); cl.setContentsMargins(0,0,0,0)

        def section_card(title, title_color, bg=C_CARD):
            card = make_card(); inner_lay = QVBoxLayout(card); inner_lay.setContentsMargins(0,0,0,0)
            top_bar = QFrame(); top_bar.setFixedHeight(4)
            top_bar.setStyleSheet(f"background:{title_color}; border-radius:10px 10px 0 0;")
            inner_lay.addWidget(top_bar)
            body = QWidget(); body.setStyleSheet(f"background:transparent;")
            body_lay = QVBoxLayout(body); body_lay.setContentsMargins(20,14,20,16); body_lay.setSpacing(8)
            hdr = QLabel(title); hdr.setStyleSheet(f"font-weight:700; font-size:10pt; color:{title_color};")
            body_lay.addWidget(hdr)
            inner_lay.addWidget(body)
            return card, body_lay

        def info_text(parent_lay, text):
            lbl = QLabel(text); lbl.setWordWrap(True)
            lbl.setStyleSheet(f"color:{C_TEXT}; font-size:10pt;"); parent_lay.addWidget(lbl)

        def bullet(parent_lay, text, color=C_RED):
            row = QHBoxLayout(); row.setSpacing(8)
            dot = QLabel("▸"); dot.setStyleSheet(f"color:{color}; font-weight:700; font-size:11pt; min-width:14px;")
            txt = QLabel(text); txt.setWordWrap(True); txt.setStyleSheet(f"color:{C_TEXT}; font-size:10pt;")
            row.addWidget(dot,0,Qt.AlignTop); row.addWidget(txt,1); parent_lay.addLayout(row)

        # About summary
        card, body = section_card("👤  ABOUT", C_RED)
        info_text(body,
            "Quality Assurance Executive with 2+ years of experience in Electronics Manufacturing "
            "Services (EMS). Exposure to Automotive, Consumer, and Industrial verticals. Expertise "
            "in SMT, THT, PCBA inspection, and end-to-end quality management aligned with IPC "
            "standards and IATF/ISO frameworks.")
        cl.addWidget(card)

        # Two-column: contributions + skills
        two_col = QHBoxLayout(); two_col.setSpacing(14)

        cont_card, cont_body = section_card("★  KEY CONTRIBUTIONS", C_RED)
        for txt in [
            "30%+ reduction in inspection errors via GEMBA digitalization — replaced paper QC with Python automation.",
            "Built & deployed the OQC Inspection Tool — guided inspection, barcode validation, Excel logs, IPC reference.",
            "Led Kaizen initiatives for cycle time and first-pass yield improvement across SMT and THT lines.",
            "Barcode-based PCBA traceability enabling full lot recall and RCA for customer complaints.",
        ]: bullet(cont_body, txt)
        two_col.addWidget(cont_card,1)

        sk_card, sk_body = section_card("⚡  TECHNICAL SKILLS", C_SUCCESS)
        def skill_group(parent, title, color, skills):
            t_lbl = QLabel(title); t_lbl.setStyleSheet(f"font-size:9pt; font-weight:700; color:{C_MUTED}; padding-top:6px;")
            parent.addWidget(t_lbl)
            chips_w = QWidget(); chips_lay = QHBoxLayout(chips_w); chips_lay.setContentsMargins(0,0,0,0); chips_lay.setSpacing(4)
            for sk in skills:
                chip = QLabel(sk)
                chip.setStyleSheet(f"background:{color}; color:white; border-radius:4px; padding:3px 8px; font-size:8pt; font-weight:600;")
                chips_lay.addWidget(chip)
            chips_lay.addStretch(); parent.addWidget(chips_w)
        skill_group(sk_body,"Quality Systems",C_RED,["APQP","PPAP","FMEA","Control Plans","MSA","SPC","8D","Kaizen","COPQ"])
        skill_group(sk_body,"Standards",C_SUCCESS,["IPC-A-610","ISO 9001","IATF 16949","AEC-Q100"])
        skill_group(sk_body,"Technical",C_WARNING,["SMT","THT","PCBA","AOI","ICT","FCT","BGA Rework"])
        skill_group(sk_body,"Software",C_PURPLE,["Python","VBA","Power BI","SAP QM"])
        two_col.addWidget(sk_card,1)
        cl.addLayout(two_col)

        # Projects
        proj_card, proj_body = section_card("🔧  PROJECTS BUILT", C_WARNING)
        proj_grid = QGridLayout(); proj_grid.setSpacing(10)
        for idx,(pname,pdesc,ptech) in enumerate([
            ("OQC Inspection Tool v4.5","Shop-floor QC platform — guided inspection, barcode validation, Excel logs, IPC module","Python · Tkinter · OpenPyXL"),
            ("Barcode Verification System","Eliminated manual serial number entry errors at outgoing quality station","Python · PyQt5 · SQLite"),
            ("GEMBA Analytics Dashboard","Real-time production analytics with drill-down by line and product","Python · Excel · Power BI"),
            ("Inspection Report Automation","Auto-generated formatted PDF reports from Excel inspection data","VBA · Excel"),
        ]):
            pf = make_card(); pf.setStyleSheet(f"background:#F7F9FC; border:1px solid {C_BORDER}; border-radius:8px;")
            pl = QVBoxLayout(pf); pl.setContentsMargins(12,10,12,10); pl.setSpacing(4)
            n = QLabel(pname); n.setStyleSheet(f"font-weight:700; color:{C_TEXT}; font-size:10pt;"); pl.addWidget(n)
            d = QLabel(pdesc); d.setWordWrap(True); d.setStyleSheet(f"color:{C_MUTED}; font-size:9pt;"); pl.addWidget(d)
            tp = QLabel(ptech); tp.setStyleSheet(f"background:{C_NAVY}; color:{C_WARNING}; border-radius:4px; padding:3px 8px; font-size:8pt; font-weight:600;")
            pl.addWidget(tp, alignment=Qt.AlignLeft)
            proj_grid.addWidget(pf, idx//2, idx%2)
        proj_body.addLayout(proj_grid); cl.addWidget(proj_card)

        # Education + Achievements
        edu_row = QHBoxLayout(); edu_row.setSpacing(14)
        edu_card, edu_body = section_card("🎓  EDUCATION", C_PURPLE)
        for deg,inst,yr,score in [
            ("B.E. — Electronics & Communication","Amruta Institute, Bengaluru","2019 – 2023","CGPA 7.77"),
            ("PUC (Science)","Vishwamanava Pre-University College","","76.66%"),
            ("SSLC","St. John's English Medium School","","70.08%"),
        ]:
            ef = QFrame(); ef.setStyleSheet(f"background:#F7F9FC; border-radius:6px;")
            el = QVBoxLayout(ef); el.setContentsMargins(10,8,10,8); el.setSpacing(2)
            deg_lbl = QLabel(deg); deg_lbl.setStyleSheet(f"font-weight:700; color:{C_TEXT}; font-size:10pt;")
            inst_lbl = QLabel(inst); inst_lbl.setStyleSheet(f"color:{C_MUTED}; font-size:9pt;")
            el.addWidget(deg_lbl); el.addWidget(inst_lbl)
            score_row = QHBoxLayout()
            if yr:
                yr_lbl = QLabel(yr); yr_lbl.setStyleSheet(f"color:{C_MUTED}; font-size:8pt;")
                score_row.addWidget(yr_lbl)
            score_row.addStretch()
            score_lbl = QLabel(score); score_lbl.setStyleSheet(f"color:{C_SUCCESS}; font-weight:700; font-size:9pt;")
            score_row.addWidget(score_lbl)
            el.addLayout(score_row)
            edu_body.addWidget(ef)
        edu_row.addWidget(edu_card,1)

        ach_card, ach_body = section_card("🏆  ACHIEVEMENTS", C_ORANGE)
        for ach in [
            "Best Kaizen of the Quarter — digitizing the GEMBA walk checklist process.",
            "Zero customer escapes over 12 consecutive months on managed PCBA lines.",
            "40% reduction in first-article inspection time via checkpoint image system.",
            "4 automation tools built and deployed in active production use.",
        ]: bullet(ach_body, ach, C_ORANGE)
        edu_row.addWidget(ach_card,1)
        cl.addLayout(edu_row)

        # Contact
        cont_c, cont_b = section_card("📞  CONTACT", C_RED)
        cont_grid = QGridLayout(); cont_grid.setSpacing(10)
        for idx,(icon,lbl_t,val,color) in enumerate([
            ("✉","Email","sshrinidhi664@gmail.com",C_RED),
            ("☎","Phone","+91-9902144764",C_SUCCESS),
            ("🔗","LinkedIn","linkedin.com/in/Shrinidhi-S",C_INFO),
            ("💻","GitHub","github.com/Shrinidhi-ECE",C_WARNING),
        ]):
            cf = QFrame(); cf.setStyleSheet(f"background:#F7F9FC; border-radius:6px;")
            cfl = QVBoxLayout(cf); cfl.setContentsMargins(14,10,14,10); cfl.setSpacing(3)
            icon_lbl = QLabel(f"{icon}  {lbl_t}"); icon_lbl.setStyleSheet(f"color:{C_MUTED}; font-size:8pt;")
            val_lbl  = QLabel(val);               val_lbl.setStyleSheet(f"color:{color}; font-weight:700; font-size:10pt;")
            cfl.addWidget(icon_lbl); cfl.addWidget(val_lbl)
            cont_grid.addWidget(cf, idx//2, idx%2)
        cont_b.addLayout(cont_grid); cl.addWidget(cont_c)
        cl.addStretch()

        scroll.setWidget(content); lay.addWidget(scroll)


# ══════════════════════════════════════════════════════════════════════════════
#  DASHBOARD PAGE
# ══════════════════════════════════════════════════════════════════════════════
class DashboardPage(QWidget):
    def __init__(self, operator: dict, parent=None):
        super().__init__(parent)
        self.operator = operator
        self.setStyleSheet(f"background:{C_BG};")
        lay = QVBoxLayout(self); lay.setContentsMargins(20,16,20,20); lay.setSpacing(16)

        # req #13 — welcome banner header
        banner = QFrame()
        banner.setStyleSheet(f"""QFrame {{
            background: qlineargradient(x1:0,y1:0,x2:1,y2:0, stop:0 {C_RED}, stop:1 {C_NAVY});
            border-radius:12px; }}""")
        b_lay = QHBoxLayout(banner); b_lay.setContentsMargins(24,16,24,16)
        logo_lbl = QLabel(); logo_lbl.setPixmap(make_logo_pixmap(180,52))
        b_lay.addWidget(logo_lbl); b_lay.addStretch()
        greet_lay = QVBoxLayout(); greet_lay.setSpacing(2)
        greet = QLabel(f"{tr('welcome')}, {operator['full_name']}  👋")
        greet.setStyleSheet("color:white; font-size:16pt; font-weight:700; background:transparent;")
        sub = QLabel(f"{operator['role'].capitalize()}  ·  {datetime.datetime.now().strftime('%A, %d %b %Y')}")
        sub.setStyleSheet("color:rgba(255,255,255,0.75); font-size:10pt; background:transparent;")
        dev = QLabel("Developed by Shrinidhi S  |  QA Executive")
        dev.setStyleSheet("color:rgba(255,255,255,0.45); font-size:8pt; background:transparent;")
        greet_lay.addWidget(greet); greet_lay.addWidget(sub); greet_lay.addWidget(dev)
        b_lay.addLayout(greet_lay); lay.addWidget(banner)

        total_sessions, total_qty = db_today_stats()
        def _count_products():
            c=0
            for p in db_get_projects(): c+=len(db_get_products(p["id"]))
            return c

        stats = [
            ("Sessions Today",      str(total_sessions), C_INFO),
            ("Total Qty Today",     str(total_qty),      C_SUCCESS),
            ("Products Configured", str(_count_products()),C_WARNING),
            ("Active Projects",     str(len(db_get_projects())), C_PURPLE),
        ]
        stat_row = QHBoxLayout(); stat_row.setSpacing(12)
        for label, value, color in stats:
            card = make_card(); cl = QVBoxLayout(card); cl.setContentsMargins(20,16,20,16)
            v = QLabel(value); v.setAlignment(Qt.AlignCenter)
            v.setStyleSheet(f"font-size:26pt; font-weight:800; color:{color};")
            l = QLabel(label); l.setAlignment(Qt.AlignCenter)
            l.setStyleSheet(f"color:{C_MUTED}; font-size:9pt;")
            cl.addWidget(v); cl.addWidget(l); stat_row.addWidget(card)
        lay.addLayout(stat_row)

        act_title = QLabel(tr("recent_activity"))
        act_title.setStyleSheet(f"font-size:12pt; font-weight:700; color:{C_TEXT};")
        lay.addWidget(act_title)

        cols = ["Time","Operator","Project","Product","1st Serial","Last Serial","Qty"]
        self.table = make_table(cols); self.table.setFixedHeight(220)
        lay.addWidget(self.table); lay.addStretch()
        self.refresh()

    def refresh(self):
        sessions = db_get_sessions(limit=20); self.table.setRowCount(0)
        for s in sessions:
            r = self.table.rowCount(); self.table.insertRow(r)
            self.table.setItem(r,0,QTableWidgetItem(s.get("started_at","")[:16]))
            self.table.setItem(r,1,QTableWidgetItem(s.get("op_name","—")))
            self.table.setItem(r,2,QTableWidgetItem(s.get("proj_name","—")))
            self.table.setItem(r,3,QTableWidgetItem(s.get("prod_name","—")))
            self.table.setItem(r,4,QTableWidgetItem(s.get("first_serial") or "—"))
            self.table.setItem(r,5,QTableWidgetItem(s.get("last_serial") or "—"))
            q = QTableWidgetItem(str(s["quantity"]) if s.get("quantity") is not None else "—")
            q.setTextAlignment(Qt.AlignCenter)
            if s.get("quantity"): q.setForeground(QColor(C_SUCCESS))
            self.table.setItem(r,6,q)
        self.table.resizeColumnsToContents()


# ══════════════════════════════════════════════════════════════════════════════
#  MAIN WINDOW
# ══════════════════════════════════════════════════════════════════════════════
class MainWindow(QMainWindow):
    def __init__(self, operator: dict):
        super().__init__()
        self.operator = operator
        self.setWindowTitle(f"Kaynes Electronics — {tr('app_title')} v3.1  |  Dev: Shrinidhi S")
        self.setMinimumSize(1200, 720)
        self._setup_menubar()
        self._setup_ui()
        self.showMaximized()

    def _setup_menubar(self):
        mb = self.menuBar()
        mb.setStyleSheet(f"""
            QMenuBar {{ background:{C_NAVY}; color:white; border-bottom:2px solid {C_RED}; font-size:10pt; }}
            QMenuBar::item {{ padding:6px 14px; }}
            QMenuBar::item:selected {{ background:{C_NAV_HOVER}; }}
            QMenu {{ background:{C_NAVY}; color:white; border:1px solid {C_RED}; }}
            QMenu::item {{ padding:8px 24px; }}
            QMenu::item:selected {{ background:{C_RED}; color:white; }}
        """)
        lang_menu = mb.addMenu(f"🌐  {tr('language')}")
        for lang in _LANG.keys():
            act = QAction(lang,self); act.triggered.connect(lambda checked,l=lang: self._set_lang(l))
            lang_menu.addAction(act)
        # req #10 — EXE builder removed per requirements

    def _setup_ui(self):
        central = QWidget(); self.setCentralWidget(central)
        root = QHBoxLayout(central); root.setContentsMargins(0,0,0,0); root.setSpacing(0)

        # req #4 — wider nav (NAV_WIDTH=240), full logo visible
        nav = QWidget(); nav.setFixedWidth(NAV_WIDTH)
        nav.setStyleSheet(f"background:{C_NAVY};")
        nav_lay = QVBoxLayout(nav); nav_lay.setContentsMargins(0,0,0,0); nav_lay.setSpacing(0)

        # Logo section — full logo visible, larger frame
        logo_frame = QFrame(); logo_frame.setFixedHeight(120)
        logo_frame.setStyleSheet(f"background:{C_RED_DARK}; border-bottom:3px solid {C_RED};")
        lf_lay = QVBoxLayout(logo_frame); lf_lay.setContentsMargins(10,8,10,8); lf_lay.setAlignment(Qt.AlignCenter)
        logo_lbl = QLabel(); logo_lbl.setPixmap(make_logo_pixmap(NAV_WIDTH-16, 74))
        logo_lbl.setAlignment(Qt.AlignCenter); lf_lay.addWidget(logo_lbl)
        app_name_lbl = QLabel("BVS v3.1"); app_name_lbl.setAlignment(Qt.AlignCenter)
        app_name_lbl.setStyleSheet("color:rgba(255,255,255,0.45); font-size:7pt; background:transparent;")
        lf_lay.addWidget(app_name_lbl)
        nav_lay.addWidget(logo_frame)

        # req #1 — nav items match reference image style
        self._nav_btns = {}
        is_admin = (self.operator["role"]=="admin")
        items = [
            ("dashboard", "🏠", "Dashboard",    True),
            ("scanning",  "🔍", "Scanning",     True),
            ("projects",  "📁", "Projects",     is_admin),
            ("products",  "📦", "Products",     is_admin),
            ("operators", "👥", "Users",        is_admin),
            ("logs",      "📊", "Scan Logs",    True),
            ("about",     "👤", "About",        True),
        ]
        self._stack = QStackedWidget(); self._pages = {}

        for key, icon, label, visible in items:
            if not visible: continue
            btn = QPushButton(f"  {icon}   {label}")
            btn.setFixedHeight(52); btn.setCheckable(True)
            btn.setStyleSheet(f"""
                QPushButton {{
                    background:transparent; color:rgba(255,255,255,0.55);
                    border:none; text-align:left; padding-left:18px;
                    font-size:11pt; font-weight:500;
                    border-left:4px solid transparent;
                }}
                QPushButton:hover {{
                    background:{C_NAV_HOVER}; color:white;
                    border-left:4px solid rgba(139,26,26,0.5);
                }}
                QPushButton:checked {{
                    background:{C_NAV_HOVER}; color:white;
                    border-left:4px solid {C_RED}; font-weight:700;
                }}
            """)
            btn.clicked.connect(lambda checked, k=key: self._nav_to(k))
            nav_lay.addWidget(btn); self._nav_btns[key] = btn

        nav_lay.addStretch()

        # User info footer
        user_frame = QFrame()
        user_frame.setStyleSheet(f"background:{C_RED_DARK}; border-top:2px solid {C_RED};")
        uf_lay = QVBoxLayout(user_frame); uf_lay.setContentsMargins(14,10,14,10); uf_lay.setSpacing(3)
        uname = QLabel(f"👤  {self.operator['full_name']}")
        uname.setStyleSheet("color:white; font-weight:700; font-size:10pt; background:transparent;")
        urole = QLabel(self.operator["role"].capitalize())
        urole.setStyleSheet("color:rgba(255,255,255,0.6); font-size:9pt; background:transparent;")
        logout_btn = QPushButton("🚪  Logout"); logout_btn.setFixedHeight(34)
        logout_btn.setStyleSheet(f"""
            QPushButton {{ background:{C_RED}; color:white; border:none; border-radius:6px; font-size:9pt; font-weight:600; }}
            QPushButton:hover {{ background:{C_RED_DARK}; }}
        """)
        logout_btn.clicked.connect(self._logout)
        uf_lay.addWidget(uname); uf_lay.addWidget(urole); uf_lay.addWidget(logout_btn)
        # req #5 — developer credit in nav footer
        dev_lbl = QLabel("Dev: Shrinidhi S"); dev_lbl.setAlignment(Qt.AlignCenter)
        dev_lbl.setStyleSheet("color:rgba(255,255,255,0.30); font-size:7pt; background:transparent;")
        uf_lay.addWidget(dev_lbl)
        nav_lay.addWidget(user_frame)

        # Pages
        self._pages["dashboard"] = DashboardPage(self.operator)
        self._pages["scanning"]  = ScanningPage(self.operator)
        self._pages["logs"]      = LogsPage(self.operator)
        self._pages["about"]     = AboutPage()

        if is_admin:
            proj_page = ProjectsPage(self.operator)
            prod_page = ProductsPage(self.operator)
            ops_page  = OperatorsPage(self.operator)
            proj_page.project_selected.connect(
                lambda pid,name: self._go_products(pid,name,prod_page))
            self._pages["projects"]  = proj_page
            self._pages["products"]  = prod_page
            self._pages["operators"] = ops_page

        for page in self._pages.values(): self._stack.addWidget(page)
        root.addWidget(nav); root.addWidget(self._stack,1)

        # Status bar
        sb = QStatusBar()
        sb.setStyleSheet(f"background:{C_NAVY}; color:white; font-size:9pt;")
        self.setStatusBar(sb)
        dev_status = QLabel("  Developed by Shrinidhi S  |  Quality Assurance Executive  |  Kaynes Electronics  ")
        dev_status.setStyleSheet(f"color:rgba(255,255,255,0.5); font-size:8pt;")
        sb.addWidget(dev_status)
        self._clock_lbl = QLabel(); self._clock_lbl.setStyleSheet("color:white;")
        sb.addPermanentWidget(self._clock_lbl)
        self._timer = QTimer(); self._timer.timeout.connect(self._tick); self._timer.start(1000); self._tick()
        self._nav_to("dashboard")

    def _nav_to(self, key: str):
        for k, btn in self._nav_btns.items(): btn.setChecked(k==key)
        if key in self._pages:
            self._stack.setCurrentWidget(self._pages[key])
            if hasattr(self._pages[key],"refresh"): self._pages[key].refresh()

    def _go_products(self, pid, name, prod_page):
        prod_page.select_project(pid,name); self._nav_to("products")

    def _tick(self):
        self._clock_lbl.setText(datetime.datetime.now().strftime("  🕐  %H:%M:%S    %d-%b-%Y  "))

    def _set_lang(self, lang: str):
        set_language(lang)
        _msg_box(self,"info","Language",f"Language set to {lang}.\nPlease restart the application.")

    def _about(self): self._nav_to("about")

    def _logout(self):
        r = _msg_box(self,"q","Logout","Are you sure you want to logout?")
        if r==QMessageBox.Yes:
            self.close()
            dlg = LoginDialog()
            if dlg.exec_()==QDialog.Accepted:
                self.__new_window = MainWindow(dlg.logged_in_user); self.__new_window.show()


# ══════════════════════════════════════════════════════════════════════════════
#  LOGIN DIALOG  — wider, two-column, language panel, developer credit
# ══════════════════════════════════════════════════════════════════════════════
class LoginDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.logged_in_user = None
        self.setWindowTitle("Kaynes Electronics — Login")
        self.setWindowFlags(Qt.Dialog | Qt.WindowCloseButtonHint)
        # Wider dialog so title fits fully
        self.setFixedSize(940, 580)
        self.setStyleSheet(f"background:{C_BG};")

        root = QHBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        # ── LEFT PANEL: branding + language + developer ──────────────────
        left_panel = QFrame()
        left_panel.setFixedWidth(420)
        left_panel.setStyleSheet(f"""
            QFrame {{
                background: qlineargradient(x1:0,y1:0,x2:0,y2:1,
                    stop:0 {C_RED_DARK}, stop:0.5 {C_NAVY}, stop:1 #0D0D1A);
            }}
        """)
        lp_lay = QVBoxLayout(left_panel)
        lp_lay.setContentsMargins(30, 36, 30, 24)
        lp_lay.setSpacing(0)

        # Logo
        logo_lbl = QLabel()
        logo_lbl.setPixmap(make_logo_pixmap(340, 90))
        logo_lbl.setAlignment(Qt.AlignCenter)
        lp_lay.addWidget(logo_lbl)
        lp_lay.addSpacing(16)

        # App title — single line, full width
        title_lbl = QLabel("BARCODE VERIFICATION SYSTEM")
        title_lbl.setAlignment(Qt.AlignCenter)
        title_lbl.setWordWrap(False)
        title_lbl.setStyleSheet(
            "color:white; font-size:14pt; font-weight:900; "
            "letter-spacing:1px; background:transparent;")
        lp_lay.addWidget(title_lbl)
        lp_lay.addSpacing(6)

        sub_lbl = QLabel("Kaynes Electronics  ·  Manufacturing Label QC")
        sub_lbl.setAlignment(Qt.AlignCenter)
        sub_lbl.setWordWrap(True)
        sub_lbl.setStyleSheet("color:rgba(255,255,255,0.55); font-size:9pt; background:transparent;")
        lp_lay.addWidget(sub_lbl)
        lp_lay.addSpacing(28)

        # Divider
        div = QFrame(); div.setFixedHeight(1)
        div.setStyleSheet(f"background:rgba(255,255,255,0.15);")
        lp_lay.addWidget(div)
        lp_lay.addSpacing(24)

        # Language selector — as a dedicated section
        lang_title = QLabel("🌐  SELECT LANGUAGE")
        lang_title.setStyleSheet(
            "color:rgba(255,255,255,0.60); font-size:8pt; font-weight:700; "
            "letter-spacing:1px; background:transparent;")
        lp_lay.addWidget(lang_title)
        lp_lay.addSpacing(8)

        self.lang_cb = QComboBox()
        self.lang_cb.addItems(list(_LANG.keys()))
        self.lang_cb.setFixedHeight(42)
        self.lang_cb.setStyleSheet(f"""
            QComboBox {{
                border:2px solid rgba(255,255,255,0.25); border-radius:8px;
                padding:0 14px; background:rgba(255,255,255,0.10);
                color:white; font-size:11pt; font-weight:600;
            }}
            QComboBox:hover {{ border-color:rgba(255,255,255,0.50); }}
            QComboBox::drop-down {{ border:none; width:24px; }}
            QComboBox QAbstractItemView {{
                background:{C_NAVY}; color:white;
                selection-background-color:{C_RED};
            }}
        """)
        self.lang_cb.currentTextChanged.connect(lambda t: set_language(t))
        lp_lay.addWidget(self.lang_cb)

        lp_lay.addStretch()

        # Developer card
        dev_card = QFrame()
        dev_card.setStyleSheet(f"background:rgba(255,255,255,0.07); border-radius:8px;")
        dc_lay = QVBoxLayout(dev_card); dc_lay.setContentsMargins(14, 12, 14, 12); dc_lay.setSpacing(2)
        dev_title = QLabel("DEVELOPED BY")
        dev_title.setStyleSheet("color:rgba(255,255,255,0.45); font-size:7pt; font-weight:700; letter-spacing:1px; background:transparent;")
        dev_name = QLabel("Shrinidhi S")
        dev_name.setStyleSheet(f"color:{C_WARNING}; font-size:12pt; font-weight:800; background:transparent;")
        dev_role = QLabel("Quality Assurance Executive")
        dev_role.setStyleSheet("color:rgba(255,255,255,0.60); font-size:9pt; background:transparent;")
        dev_co = QLabel("Kaynes Electronics")
        dev_co.setStyleSheet("color:rgba(255,255,255,0.40); font-size:8pt; background:transparent;")
        dc_lay.addWidget(dev_title); dc_lay.addWidget(dev_name)
        dc_lay.addWidget(dev_role); dc_lay.addWidget(dev_co)
        lp_lay.addWidget(dev_card)
        lp_lay.addSpacing(10)

        ver_lbl = QLabel("v3.1  Advanced Edition")
        ver_lbl.setAlignment(Qt.AlignCenter)
        ver_lbl.setStyleSheet("color:rgba(255,255,255,0.25); font-size:8pt; background:transparent;")
        lp_lay.addWidget(ver_lbl)

        root.addWidget(left_panel)

        # ── RIGHT PANEL: login form ──────────────────────────────────────
        right_panel = QFrame()
        right_panel.setStyleSheet(f"background:{C_BG};")
        rp_lay = QVBoxLayout(right_panel)
        rp_lay.setContentsMargins(48, 48, 48, 32)
        rp_lay.setSpacing(0)

        sign_in_lbl = QLabel("Sign In")
        sign_in_lbl.setStyleSheet(f"color:{C_TEXT}; font-size:22pt; font-weight:800;")
        rp_lay.addWidget(sign_in_lbl)
        rp_lay.addSpacing(4)

        welcome_lbl = QLabel("Welcome back! Please enter your credentials.")
        welcome_lbl.setStyleSheet(f"color:{C_MUTED}; font-size:10pt;")
        rp_lay.addWidget(welcome_lbl)
        rp_lay.addSpacing(28)

        fstyle = f"""
            QLineEdit {{
                border:2px solid {C_BORDER}; border-radius:10px;
                padding:0 16px; font-size:11pt; background:white; color:{C_TEXT};
            }}
            QLineEdit:focus {{ border-color:{C_RED}; background:white; }}
        """
        lbl_style = f"color:{C_TEXT}; font-weight:600; font-size:10pt; margin-bottom:4px;"

        u_lbl = QLabel(tr("username")); u_lbl.setStyleSheet(lbl_style)
        # Dropdown showing all active authorized users
        self.user_e = QComboBox()
        self.user_e.setEditable(True)
        self.user_e.setFixedHeight(48)
        self.user_e.setStyleSheet(f"""
            QComboBox {{
                border:2px solid {C_BORDER}; border-radius:10px;
                padding:0 16px; font-size:11pt; background:white; color:{C_TEXT};
            }}
            QComboBox:focus {{ border-color:{C_RED}; }}
            QComboBox::drop-down {{ border:none; width:30px; }}
            QComboBox QAbstractItemView {{
                background:white; color:{C_TEXT}; border:1px solid {C_BORDER};
                selection-background-color:{C_RED}; selection-color:white;
                font-size:11pt;
            }}
        """)
        self.user_e.lineEdit().setPlaceholderText("Select or enter username")
        # Populate with active operators
        try:
            operators = db_get_operators()
            self.user_e.addItem("")  # blank first
            for op in operators:
                if op.get("active", 1):
                    self.user_e.addItem(f"{op['full_name']}  [{op['role'].upper()}]", op["username"])
        except Exception:
            pass
        rp_lay.addWidget(u_lbl); rp_lay.addWidget(self.user_e)
        rp_lay.addSpacing(16)

        p_lbl = QLabel(tr("password")); p_lbl.setStyleSheet(lbl_style)
        self.pass_e = QLineEdit(); self.pass_e.setPlaceholderText("Enter your password")
        self.pass_e.setEchoMode(QLineEdit.Password)
        self.pass_e.setFixedHeight(48); self.pass_e.setStyleSheet(fstyle)
        self.pass_e.returnPressed.connect(self._try_login)
        rp_lay.addWidget(p_lbl); rp_lay.addWidget(self.pass_e)
        rp_lay.addSpacing(12)

        self.error_lbl = QLabel("")
        self.error_lbl.setAlignment(Qt.AlignCenter)
        self.error_lbl.setStyleSheet(
            f"color:{C_DANGER}; font-weight:600; font-size:10pt; "
            f"background:#FEF0F0; border-radius:6px; padding:6px;")
        self.error_lbl.setVisible(False)
        rp_lay.addWidget(self.error_lbl)
        rp_lay.addSpacing(8)

        login_btn = QPushButton("LOGIN  →")
        login_btn.setFixedHeight(54)
        login_btn.setStyleSheet(f"""
            QPushButton {{
                background:{C_RED}; color:white; border:none; border-radius:10px;
                font-size:14pt; font-weight:800; letter-spacing:2px;
            }}
            QPushButton:hover   {{ background:{C_RED_DARK}; }}
            QPushButton:pressed {{ background:{C_RED_LITE}; }}
        """)
        login_btn.clicked.connect(self._try_login)
        rp_lay.addWidget(login_btn)
        rp_lay.addSpacing(10)

        hint = QLabel("Default admin: admin / admin123")
        hint.setAlignment(Qt.AlignCenter)
        hint.setStyleSheet(f"color:{C_MUTED}; font-size:8pt;")
        rp_lay.addWidget(hint)
        rp_lay.addStretch()

        # Footer inside right panel
        footer_lbl = QLabel("© Kaynes Electronics  ·  All Rights Reserved  ·  Developed by Shrinidhi S")
        footer_lbl.setAlignment(Qt.AlignCenter)
        footer_lbl.setStyleSheet(f"color:{C_MUTED}; font-size:8pt; padding-top:8px;")
        rp_lay.addWidget(footer_lbl)

        root.addWidget(right_panel, 1)

    def _try_login(self):
        # Get actual username: item data stores the real username, display text shows full name
        idx = self.user_e.currentIndex()
        if idx > 0 and self.user_e.itemData(idx):
            user = self.user_e.itemData(idx)
        else:
            user = self.user_e.currentText().strip()
        pw = self.pass_e.text()
        if not user or not pw:
            self.error_lbl.setText("Please enter username and password.")
            self.error_lbl.setVisible(True)
            return
        op = db_authenticate(user, pw)
        if op:
            self.logged_in_user = op
            self.accept()
        else:
            self.error_lbl.setText(tr("invalid_login"))
            self.error_lbl.setVisible(True)
            self.pass_e.clear()
            self.pass_e.setFocus()
            self._shake()

    def _shake(self):
        orig = self.pos()
        for t, dx in [(0,8),(60,-8),(120,8),(180,-8),(240,0)]:
            QTimer.singleShot(t, lambda x=dx: self.move(orig.x()+x, orig.y()))


# ══════════════════════════════════════════════════════════════════════════════
#  ENTRY POINT
# ══════════════════════════════════════════════════════════════════════════════
def main():
    app = QApplication(sys.argv)
    app.setApplicationName("Kaynes BVS")
    app.setOrganizationName("Kaynes Electronics")
    palette = QPalette()
    palette.setColor(QPalette.Window,          QColor(C_BG))
    palette.setColor(QPalette.WindowText,      QColor(C_TEXT))
    palette.setColor(QPalette.Base,            QColor(C_CARD))
    palette.setColor(QPalette.AlternateBase,   QColor("#F7F8FA"))
    palette.setColor(QPalette.Text,            QColor(C_TEXT))
    palette.setColor(QPalette.Button,          QColor(C_RED))
    palette.setColor(QPalette.ButtonText,      QColor("white"))
    palette.setColor(QPalette.Highlight,       QColor(C_RED))
    palette.setColor(QPalette.HighlightedText, QColor("white"))
    app.setPalette(palette)
    app.setFont(QFont(FONT_BODY,10))

    try:
        init_db()
    except Exception as e:
        import traceback
        QMessageBox.critical(None,"Database Error",
            f"Failed to initialise database:\n\n{traceback.format_exc()}"); sys.exit(1)

    try:
        dlg = LoginDialog(); dlg.setModal(True)
        if dlg.exec_()==QDialog.Accepted and dlg.logged_in_user:
            window = MainWindow(dlg.logged_in_user); window.show(); sys.exit(app.exec_())
        else: sys.exit(0)
    except Exception as e:
        import traceback
        QMessageBox.critical(None,"Startup Error",
            f"An unexpected error occurred:\n\n{traceback.format_exc()}"); sys.exit(1)


if __name__=="__main__":
    def _global_except_hook(exc_type, exc_value, exc_tb):
        import traceback
        msg = "".join(traceback.format_exception(exc_type,exc_value,exc_tb))
        try:
            a = QApplication.instance()
            if a is None: a = QApplication(sys.argv)
            QMessageBox.critical(None,"Unhandled Error",msg)
        except Exception: print(msg,file=sys.stderr)
        sys.exit(1)
    sys.excepthook = _global_except_hook
    main()
