"""Native, task-scoped read-only status panel. Never injects input or invents heartbeats."""
import argparse
import ctypes
from datetime import datetime
import hashlib
import json
from pathlib import Path
import sys
import time
import tkinter as tk
from tkinter import ttk

STEPS_FA = {
    'environment': 'بررسی متلب و پیش‌نیاز گیرنده',
    'acquisition': 'دریافت واقعی نمونه‌های I/Q',
    'architecture': 'ساخت ساختار پروژه',
    'dsp': 'ساخت و آزمون اف‌اف‌تی و ولچ',
    'app': 'ساخت برنامه در اپ دیزاینر',
    'live': 'دریافت زنده، تنظیم فرکانس و توقف',
    'enhancements': 'آبشاری، قله‌ها و نگهداری بیشینه',
    'acceptance': 'آزمون یکپارچه با سخت‌افزار',
    'reports': 'گزارش‌های پژوهشی و راهنما',
    'delivery': 'بازگشایی و بررسی بستهٔ تحویل',
}
THEMES = {
    'dark': {'bg': '#0B1120', 'surface': '#0F172A', 'fg': '#F8FAFC',
             'muted': '#CBD5E1', 'line': '#334155', 'accent': '#38BDF8',
             'ok': '#6EE7B7', 'warn': '#FCD34D', 'error': '#FCA5A5'},
    'light': {'bg': '#F8FAFC', 'surface': '#FFFFFF', 'fg': '#0F172A',
              'muted': '#475569', 'line': '#CBD5E1', 'accent': '#0369A1',
              'ok': '#047857', 'warn': '#92400E', 'error': '#B91C1C'},
}


def freshness(event, now=None):
    """An event timestamp is evidence of an update, not a persistent model connection."""
    now = time.time() if now is None else now
    stamp = event.get('updated_at')
    if not isinstance(stamp, (int, float)):
        return None, 'unknown'
    age = max(0, now - stamp)
    return age, 'fresh' if age < 120 else ('late' if age < 300 else 'unknown')


class StatusPanel:
    def __init__(self, project):
        self.project = Path(project).resolve()
        self.folder = self.project / '.jarvis'
        self.event = {}
        self.manifest = {}
        self.theme = 'dark'
        self.collapsed = False
        self.topmost = True
        self.last_content = None
        self.root = tk.Tk()
        self.root.withdraw()
        self.root.title('Engineering JARVIS Control Panel')
        self.root.minsize(350, 180)
        self.root.geometry('390x{}+{}+{}'.format(min(720, self.root.winfo_screenheight()-115), max(0, self.root.winfo_screenwidth()-418), 64))
        self.root.attributes('-topmost', True)
        self.root.protocol('WM_DELETE_WINDOW', self.close)
        self.style = ttk.Style(self.root)
        self.style.theme_use('clam')
        self.container = tk.Frame(self.root)
        self.container.pack(fill='both', expand=True, padx=18, pady=14)
        self.heading = tk.Label(self.container, text='Engineering JARVIS',
                                font=('Segoe UI', 17, 'bold'), anchor='w')
        self.heading.pack(fill='x')
        self.project_label = tk.Label(self.container, text='RF Spectrum Studio',
                                     font=('Segoe UI', 10), anchor='w')
        self.project_label.pack(fill='x', pady=(2, 12))
        self.health = tk.Label(self.container, font=('Segoe UI', 12, 'bold'),
                               anchor='e', justify='right', wraplength=345)
        self.health.pack(fill='x')
        self.age_label = tk.Label(self.container, font=('Segoe UI', 10), anchor='e')
        self.age_label.pack(fill='x', pady=(3, 10))
        self.controls = tk.Frame(self.container)
        self.controls.pack(fill='x', pady=(0, 10))
        self.collapse_btn = ttk.Button(self.controls, text='جمع کردن', command=self.collapse)
        self.collapse_btn.pack(side='right')
        self.theme_btn = ttk.Button(self.controls, text='تم روشن', command=self.switch_theme)
        self.theme_btn.pack(side='right', padx=5)
        self.pin_btn = ttk.Button(self.controls, text='همیشه بالا: بله', command=self.pin)
        self.pin_btn.pack(side='right')
        self.detail = tk.Frame(self.container)
        self.detail.pack(fill='both', expand=True)
        self.phase_label = self.label(self.detail, bold=True)
        self.progress = ttk.Progressbar(self.detail, mode='determinate', maximum=100)
        self.progress.pack(fill='x', pady=(6, 5))
        self.progress_label = self.label(self.detail)
        self.target_label = self.label(self.detail, top=8)
        self.ownership_label = self.label(self.detail)
        self.bridge_label = self.label(self.detail)
        self.action_title = self.label(self.detail, 'کار جاری', top=12, bold=True)
        self.action_label = self.label(self.detail)
        self.result_title = self.label(self.detail, 'آخرین نتیجهٔ تأییدشده', top=10, bold=True)
        self.result_label = self.label(self.detail)
        self.issue_label = self.label(self.detail, top=8)
        self.roadmap_title = self.label(self.detail, 'مراحل پروژه', top=12, bold=True)
        self.list_frame = tk.Frame(self.detail)
        self.list_frame.pack(fill='both', expand=True, pady=(5, 8))
        self.roadmap = tk.Text(self.list_frame, height=3, wrap='word', font=('Segoe UI', 10),
                              borderwidth=0, highlightthickness=0, cursor='arrow',
                              padx=8, pady=6, takefocus=False)
        self.roadmap.pack(side='left', fill='both', expand=True)
        self.scrollbar = ttk.Scrollbar(self.list_frame, command=self.roadmap.yview)
        self.scrollbar.pack(side='right', fill='y')
        self.roadmap.configure(yscrollcommand=self.scrollbar.set)
        self.roadmap.tag_configure('rtl', justify='right', spacing3=4)
        self.note = self.label(self.detail, 'برای پیام و توقف از همین گفت‌وگو استفاده کنید. بستن پنجره فقط نمایش را می‌بندد.')
        self.root.bind('<Configure>', self.resize_content)
        self.apply_theme()
        self.poll()
        self.root.deiconify()
        self.root.after(800, self.write_ready)

    def label(self, parent, text='', top=2, bold=False):
        label = tk.Label(parent, text=text, font=('Segoe UI', 10, 'bold' if bold else 'normal'),
                         anchor='e', justify='right', wraplength=345)
        label.pack(fill='x', pady=(top, 0))
        return label

    def resize_content(self, event):
        if event.widget is self.root:
            width = max(280, event.width - 40)
            for widget in self.detail.winfo_children():
                if isinstance(widget, tk.Label):
                    widget.configure(wraplength=width)
            self.health.configure(wraplength=width)

    def apply_theme(self):
        colors = THEMES[self.theme]
        def walk(widget):
            if isinstance(widget, (tk.Frame, tk.Tk)):
                widget.configure(bg=colors['bg'])
            elif isinstance(widget, tk.Label):
                widget.configure(bg=colors['bg'], fg=colors['fg'])
            for child in widget.winfo_children():
                walk(child)
        walk(self.root)
        for label in (self.project_label, self.age_label, self.progress_label, self.note):
            label.configure(fg=colors['muted'])
        self.roadmap.configure(bg=colors['surface'], fg=colors['fg'],
                               selectbackground=colors['accent'], selectforeground=colors['bg'])
        self.roadmap.tag_configure('active', foreground=colors['accent'])
        self.style.configure('TButton', font=('Segoe UI', 9), padding=(5, 5),
                             background=colors['line'], foreground=colors['fg'])
        self.style.map('TButton', background=[('active', colors['surface'])])
        self.style.configure('TProgressbar', troughcolor=colors['surface'],
                             background=colors['accent'], borderwidth=0)

    def collapse(self):
        self.collapsed = not self.collapsed
        if self.collapsed:
            self.expanded_geometry = self.root.geometry()
            self.detail.pack_forget()
            self.root.geometry('390x180')
        else:
            self.detail.pack(fill='both', expand=True)
            self.root.geometry(self.expanded_geometry)
        self.collapse_btn.configure(text='باز کردن' if self.collapsed else 'جمع کردن')

    def switch_theme(self):
        self.theme = 'light' if self.theme == 'dark' else 'dark'
        self.theme_btn.configure(text='تم تیره' if self.theme == 'light' else 'تم روشن')
        self.apply_theme()

    def pin(self):
        self.topmost = not self.topmost
        self.root.attributes('-topmost', self.topmost)
        self.pin_btn.configure(text='همیشه بالا: ' + ('بله' if self.topmost else 'خیر'))

    def read_files(self):
        try:
            self.manifest = json.loads((self.folder / 'task.json').read_text(encoding='utf-8-sig'))
            self.event = json.loads((self.folder / 'live-status.json').read_text(encoding='utf-8-sig'))
            self.read_error = None
        except (OSError, ValueError) as error:
            self.read_error = str(error)

    def poll(self):
        self.read_files()
        age, fresh = freshness(self.event)
        colors = THEMES[self.theme]
        state = self.event.get('state', 'active')
        if self.read_error:
            health, color = 'خواندن وضعیت ممکن نیست؛ اتصال نامشخص', colors['error']
        elif state == 'complete':
            health, color = 'کار ثبت‌شده پایان یافته', colors['ok']
        elif state in ('paused', 'stopped', 'awaiting_user'):
            health, color = {'paused': 'عامل در حالت مکث', 'stopped': 'اجرای عامل متوقف شده',
                              'awaiting_user': 'عامل منتظر پاسخ شماست'}[state], colors['warn']
        elif fresh == 'fresh':
            health, color = 'پیام تازه از عامل دریافت شده', colors['ok']
        elif fresh == 'late':
            health, color = 'به‌روزرسانی دیر شده؛ اتصال نامشخص', colors['warn']
        else:
            health, color = 'پیام تازه نرسیده؛ اتصال نامشخص', colors['error']
        self.health.configure(text=health, fg=color)
        if age is None:
            self.age_label.configure(text='زمان آخرین پیام: موجود نیست')
        else:
            local = datetime.fromtimestamp(self.event['updated_at']).strftime('%H:%M:%S')
            self.age_label.configure(text=f'\u200fآخرین پیام {local}  |  {int(age)} ثانیه پیش')
        self.update_content()
        self.root.after(1000, self.poll)

    def update_content(self):
        content = json.dumps([self.manifest, self.event], ensure_ascii=False, sort_keys=True)
        if content == self.last_content:
            return
        self.last_content = content
        steps = self.manifest.get('roadmap', [])
        current_id = self.event.get('step_id')
        index = next((i for i, step in enumerate(steps) if step['id'] == current_id), None)
        done = sum(step.get('state') == 'complete' for step in steps)
        digits = str.maketrans('0123456789', '۰۱۲۳۴۵۶۷۸۹')
        self.phase_label.configure(text=(('\u200fمرحلهٔ ' + str(index+1).translate(digits) + ' از ' + str(len(steps)).translate(digits) + ': ' + STEPS_FA.get(current_id, current_id))
                                         if index is not None else 'مرحلهٔ جاری مشخص نشده'))
        self.progress.configure(value=100*done/len(steps) if steps else 0)
        self.progress_label.configure(text=('\u200f' + f'{done} مرحله از {len(steps)} تأیید و تکمیل شده').translate(digits))
        self.target_label.configure(text=self.event.get('application', 'نامشخص'), anchor='w')
        self.ownership_label.configure(text='\u200fکنترل ماوس: ' + self.event.get('ownership_text', 'در اختیار کاربر'))
        self.bridge_label.configure(text='\u200fرابط کنترل: ' + self.event.get('bridge_text', 'هنوز بررسی نشده'))
        self.action_label.configure(text='\u200f' + self.event.get('action', 'هنوز کاری ثبت نشده'))
        self.result_label.configure(text='\u200f' + self.event.get('confirmed_result', 'هنوز نتیجه‌ای ثبت نشده'))
        self.issue_label.configure(text=self.event.get('issue', ''))
        self.roadmap.configure(state='normal')
        self.roadmap.delete('1.0', 'end')
        for i, step in enumerate(steps):
            tag = 'active' if step['id'] == current_id else 'normal'
            state = {'complete': 'تکمیل', 'active': 'در جریان', 'blocked': 'نیازمند اقدام',
                     'pending': 'در انتظار'}.get(step.get('state'), step.get('state', ''))
            self.roadmap.insert('end', ('\u200f' + f"{i+1}. {STEPS_FA.get(step['id'], step['title'])} — {state}\n").translate(digits), ('rtl', tag))
        self.roadmap.configure(state='disabled')

    def write_ready(self):
        self.folder.mkdir(parents=True, exist_ok=True)
        import os
        (self.folder / 'panel-ready.json').write_text(json.dumps({
            'pid': os.getpid(), 'title': self.root.title(), 'ready_at': time.time(),
            'project': str(self.project), 'mode': 'status-only',
        }, indent=2), encoding='utf-8')

    def close(self):
        (self.folder / 'panel-ready.json').unlink(missing_ok=True)
        self.root.destroy()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--project', required=True)
    args = parser.parse_args()
    mutex = None
    if sys.platform == 'win32':
        kernel = ctypes.WinDLL('kernel32', use_last_error=True)
        kernel.CreateMutexW.argtypes = [ctypes.c_void_p, ctypes.c_bool, ctypes.c_wchar_p]
        kernel.CreateMutexW.restype = ctypes.c_void_p
        name = hashlib.sha256(str(Path(args.project).resolve()).casefold().encode()).hexdigest()[:24]
        mutex = kernel.CreateMutexW(None, False, 'Local\\JarvisStatus-' + name)
        if not mutex:
            raise ctypes.WinError(ctypes.get_last_error())
        if ctypes.get_last_error() == 183:
            kernel.CloseHandle(ctypes.c_void_p(mutex))
            return
    try:
        panel = StatusPanel(args.project)
        panel.root.mainloop()
    finally:
        if mutex:
            kernel.CloseHandle(ctypes.c_void_p(mutex))


if __name__ == '__main__':
    main()
