# -*- coding: utf-8 -*-
"""Interactive AI agent chat with approval, progress and cancellation."""
import json
import threading
import tkinter as tk
from tkinter import ttk, messagebox

from .ai_provider import request_ai
from .ai_voice import record_wav, transcribe_wav, speak_text
from .ai_agent import SYSTEM_PROMPT, parse_agent_reply, execute_action, action_preview
from .shortcuts import to_tk_sequence
from .i18n import T, i18n


class AIChatWindow:
    def __init__(self, app):
        self.app = app
        self.db = app.db
        self.colors = dict(app.colors)
        self.font_family = app.font_family
        self.conversation_id = None
        self.messages = []
        self.busy = False
        self.run_active = False
        self.cancel_event = None
        self.pending_action = None
        self.agent_context = []
        self.step_count = 0
        self._updating_list = False

        self.window = tk.Toplevel(app)
        self.window.title(T("هوش مصنوعی"))
        self.window.geometry("1120x780")
        self.window.minsize(800, 580)
        self.window.configure(background=self.colors["bg"])
        self.window.protocol("WM_DELETE_WINDOW", self.close)
        self._configure_styles()
        self._build()
        self._refresh_conversations()
        if self.conversation_ids:
            self._load_conversation(self.conversation_ids[0])
        else:
            self.new_conversation()

    def _configure_styles(self):
        c = self.colors
        style = ttk.Style(self.window)
        style.configure("Agent.TFrame", background=c["bg"])
        style.configure("Agent.Side.TFrame", background=c["side_bg"])
        style.configure("Agent.TLabel", background=c["bg"], foreground=c["fg"])
        style.configure("Agent.Side.TLabel", background=c["side_bg"], foreground=c["side_fg"])
        style.configure("Agent.Title.TLabel", background=c["bg"], foreground=c["fg"],
                        font=(self.font_family, 15, "bold"))
        style.configure("Agent.Muted.TLabel", background=c["bg"], foreground=c["muted"])
        style.configure("Agent.Action.TLabelframe", background=c["card"], foreground=c["fg"])
        style.configure("Agent.Action.TLabelframe.Label", background=c["card"], foreground=c["fg"])
        style.configure("Agent.Primary.TButton", padding=(12, 8), background=c["accent"],
                        foreground=c["accent_fg"])
        style.configure("Agent.TButton", padding=(10, 7), background=c["card"], foreground=c["fg"])

    def _build(self):
        c = self.colors
        outer = ttk.Frame(self.window, style="Agent.TFrame")
        outer.pack(fill="both", expand=True)
        self.sidebar = ttk.Frame(outer, style="Agent.Side.TFrame", width=230)
        self.sidebar.pack(side="right" if i18n.rtl else "left", fill="y", padx=(0, 1))
        self.sidebar.pack_propagate(False)
        ttk.Label(self.sidebar, text=T("گفت‌وگوها"), style="Agent.Side.TLabel",
                  font=(self.font_family, 12, "bold")).pack(
            anchor="e" if i18n.rtl else "w", padx=14, pady=(18, 10))
        ttk.Button(self.sidebar, text=T("گفت‌وگوی جدید"), style="Agent.Primary.TButton",
                   command=self.new_conversation).pack(fill="x", padx=10, pady=(0, 10))
        self.conversation_list = tk.Listbox(
            self.sidebar, activestyle="none", exportselection=False, relief="flat",
            borderwidth=0, highlightthickness=0, background=c["side_bg"],
            foreground=c["side_fg"], selectbackground=c["side_active"],
            selectforeground="#ffffff", font=(self.font_family, 10))
        self.conversation_list.pack(fill="both", expand=True, padx=8, pady=(0, 8))
        self.conversation_list.bind("<<ListboxSelect>>", self._on_conversation_selected)
        ttk.Button(self.sidebar, text=T("حذف گفت‌وگوی انتخاب‌شده"), style="Agent.TButton",
                   command=self.delete_conversation).pack(fill="x", padx=10, pady=(0, 12))

        self.chat_area = ttk.Frame(outer, style="Agent.TFrame")
        self.chat_area.pack(fill="both", expand=True)
        header = ttk.Frame(self.chat_area, style="Agent.TFrame")
        header.pack(fill="x", padx=16, pady=(12, 6))
        ttk.Label(header, text=T("هوش مصنوعی"), style="Agent.Title.TLabel").pack(
            side="right" if i18n.rtl else "left")
        ttk.Label(header, text=T("عامل اجرایی مدیریت ساختمان"), style="Agent.Muted.TLabel").pack(
            side="left" if i18n.rtl else "right")

        body = ttk.Frame(self.chat_area, style="Agent.TFrame")
        body.pack(fill="both", expand=True, padx=16, pady=4)
        transcript_frame = ttk.Frame(body, style="Agent.TFrame")
        transcript_frame.pack(fill="both", expand=True)
        scroll = ttk.Scrollbar(transcript_frame, orient="vertical")
        self.transcript = tk.Text(
            transcript_frame, wrap="word", state="disabled", relief="flat",
            borderwidth=0, padx=14, pady=12, background=c["surface"],
            foreground=c["fg"], insertbackground=c["fg"],
            selectbackground=c["select_bg"], font=(self.font_family, 10),
            yscrollcommand=scroll.set)
        scroll.configure(command=self.transcript.yview)
        scroll.pack(side="right", fill="y")
        self.transcript.pack(side="left", fill="both", expand=True)
        align = "right" if i18n.rtl else "left"
        self.transcript.tag_configure("user_label", foreground=c["accent"],
            font=(self.font_family, 10, "bold"), justify=align, spacing1=10, spacing3=3)
        self.transcript.tag_configure("assistant_label", foreground=c["good"],
            font=(self.font_family, 10, "bold"), justify=align, spacing1=10, spacing3=3)
        self.transcript.tag_configure("message", foreground=c["fg"], justify=align,
            lmargin1=10, lmargin2=10, rmargin=10, spacing3=10)
        self.transcript.tag_configure("activity", foreground=c["muted"], justify=align,
            lmargin1=12, lmargin2=12, rmargin=12, spacing3=8)
        self.transcript.tag_configure("error", foreground=c["warn"], justify=align,
            spacing1=8, spacing3=8)

        self.status = ttk.Label(self.chat_area, text=T("آماده"), style="Agent.Muted.TLabel")
        self.status.pack(anchor="e" if i18n.rtl else "w", padx=18, pady=(4, 2))

        self.action_box = ttk.LabelFrame(self.chat_area, text=T("عملیات در انتظار تأیید"),
                                         style="Agent.Action.TLabelframe")
        self.action_text = tk.Text(self.action_box, height=5, wrap="word", state="disabled",
            relief="flat", borderwidth=0, padx=8, pady=7, background=c["card"],
            foreground=c["fg"], font=(self.font_family, 9))
        self.action_text.pack(fill="x", padx=8, pady=6)
        action_buttons = ttk.Frame(self.action_box, style="Agent.TFrame")
        action_buttons.pack(fill="x", padx=8, pady=(0, 8))
        self.approve_button = ttk.Button(action_buttons, text=T("تأیید و اجرا"),
            style="Agent.Primary.TButton", command=self.approve_action)
        self.approve_button.pack(side="right" if i18n.rtl else "left")
        self.reject_button = ttk.Button(action_buttons, text=T("رد این عملیات"),
            style="Agent.TButton", command=self.reject_action)
        self.reject_button.pack(side="right" if i18n.rtl else "left", padx=8)
        self.action_box.pack_forget()

        composer = ttk.Frame(self.chat_area, style="Agent.TFrame")
        composer.pack(fill="x", padx=16, pady=(4, 14))
        self.prompt = tk.Text(composer, height=3, wrap="word", undo=True, relief="solid",
            borderwidth=1, padx=10, pady=8, background=c["input"],
            foreground=c["fg"], insertbackground=c["fg"],
            selectbackground=c["select_bg"], highlightthickness=1,
            highlightbackground=c["border"], highlightcolor=c["accent"],
            font=(self.font_family, 10))
        self.prompt.pack(fill="x", expand=True, pady=(0, 8))
        self.prompt.bind("<Control-Return>", self._send_shortcut)
        buttons = ttk.Frame(composer, style="Agent.TFrame")
        buttons.pack(fill="x")
        self.send_button = ttk.Button(buttons, text=T("ارسال درخواست"),
            style="Agent.Primary.TButton", command=self.send_message)
        self.send_button.pack(side="right" if i18n.rtl else "left")
        self.stop_button = ttk.Button(buttons, text=T("توقف فوری"),
            style="Agent.TButton", command=self.stop_run, state="disabled")
        self.stop_button.pack(side="right" if i18n.rtl else "left", padx=8)
        self.mic_button = ttk.Button(buttons, text=T("میکروفون (۶ ثانیه)"),
            style="Agent.TButton", command=self.record_and_transcribe)
        self.mic_button.pack(side="right" if i18n.rtl else "left", padx=8)
        self.speak_button = ttk.Button(buttons, text=T("خواندن پاسخ"),
            style="Agent.TButton", command=self.speak_last_answer)
        self.speak_button.pack(side="right" if i18n.rtl else "left", padx=8)
        ttk.Label(buttons, text=T("هر تغییر پیش از اجرا نمایش داده می‌شود."),
                  style="Agent.Muted.TLabel").pack(side="left" if i18n.rtl else "right")
        self._bind_ai_shortcuts()


    def _bind_ai_shortcuts(self):
        """Bind configurable AI-only shortcuts on this window, respecting text focus."""
        handlers = {
            "ai_send": lambda: self.send_message(),
            "ai_new_chat": lambda: self.new_conversation(),
            "ai_focus_input": lambda: self.prompt.focus_set(),
            "ai_stop": lambda: self.stop_run(),
            "ai_read_answer": lambda: self.speak_last_answer(),
            "ai_microphone": lambda: self.record_and_transcribe(),
        }
        configured = getattr(self.app, "_shortcuts", {})
        for action, callback in handlers.items():
            sequence = to_tk_sequence(configured.get(action, ""))
            if sequence:
                self.window.bind(sequence, lambda _event, fn=callback: (fn(), "break")[1], add="+")

    def _voice_settings(self):
        return (
            self.db.get("ai_voice_endpoint", self.db.get("ai_endpoint", "")),
            self.db.get("ai_stt_model", "whisper-1"),
            self.db.get("ai_tts_model", "tts-1"),
            self.db.get("ai_tts_voice", "alloy"),
            getattr(self.app, "_ai_voice_api_key", ""),
        )

    def record_and_transcribe(self):
        if self.busy or getattr(self, "_voice_busy", False):
            return
        if self.db.get("ai_voice_enabled", "0") != "1":
            self.status.configure(text=T("ابتدا مکالمه صوتی را در تنظیمات فعال کنید."))
            return
        self._voice_busy = True
        self.mic_button.configure(state="disabled")
        self.status.configure(text=T("در حال ضبط صدا؛ شش ثانیه صحبت کنید..."))

        def worker():
            text, error = None, None
            try:
                audio = record_wav(6)
                endpoint, stt_model, _tts_model, _voice, key = self._voice_settings()
                text = transcribe_wav(audio, endpoint, stt_model, key)
            except Exception as exc:
                error = str(exc)
            def finish():
                self._voice_busy = False
                try:
                    self.mic_button.configure(state="normal")
                    if error:
                        self.status.configure(text=T("ضبط یا تبدیل گفتار ناموفق بود.") + " " + error)
                    elif text:
                        self.prompt.insert("end", text)
                        self.prompt.focus_set()
                        self.status.configure(text=T("گفتار به متن تبدیل شد؛ برای ارسال Ctrl+Enter را بزنید."))
                except tk.TclError:
                    pass
            try:
                self.window.after(0, finish)
            except tk.TclError:
                pass
        threading.Thread(target=worker, daemon=True).start()

    def _speak_async(self, text):
        if getattr(self, "_speech_busy", False):
            return
        self._speech_busy = True
        self.status.configure(text=T("در حال آماده‌سازی پاسخ صوتی..."))
        def worker():
            error = None
            try:
                endpoint, _stt_model, tts_model, voice, key = self._voice_settings()
                speak_text(text, endpoint, tts_model, voice, key)
            except Exception as exc:
                error = str(exc)
            def finish():
                self._speech_busy = False
                try:
                    if error:
                        self.status.configure(text=T("پخش پاسخ صوتی انجام نشد.") + " " + error)
                    elif not self.busy:
                        self.status.configure(text=T("پاسخ صوتی پخش شد."))
                except tk.TclError:
                    pass
            try:
                self.window.after(0, finish)
            except tk.TclError:
                pass
        threading.Thread(target=worker, daemon=True).start()

    def speak_last_answer(self):
        last = next((item["content"] for item in reversed(self.messages)
                     if item["role"] == "assistant"), "")
        if not last:
            self.status.configure(text=T("هنوز پاسخی برای پخش وجود ندارد."))
            return
        if self.db.get("ai_voice_enabled", "0") != "1":
            self.status.configure(text=T("ابتدا مکالمه صوتی را در تنظیمات فعال کنید."))
            return
        self._speak_async(last)

    def _refresh_conversations(self, select_id=None):
        rows = self.db.ai_list_conversations()
        self._updating_list = True
        try:
            self.conversation_list.delete(0, "end")
            self.conversation_ids = []
            for row in rows:
                self.conversation_ids.append(row["id"])
                self.conversation_list.insert("end", row["title"])
            if select_id in self.conversation_ids:
                index = self.conversation_ids.index(select_id)
                self.conversation_list.selection_set(index)
                self.conversation_list.activate(index)
        finally:
            self._updating_list = False

    def _load_conversation(self, conversation_id):
        if self.busy:
            return
        self.conversation_id = int(conversation_id)
        rows = self.db.ai_get_messages(self.conversation_id)
        self.messages = [{"role": row["role"], "content": row["content"]} for row in rows]
        self._render_messages()
        self.status.configure(text=T("گفت‌وگو بارگذاری شد."))

    def _on_conversation_selected(self, _event=None):
        if self._updating_list or self.busy:
            return
        selection = self.conversation_list.curselection()
        if selection and selection[0] < len(self.conversation_ids):
            selected_id = self.conversation_ids[selection[0]]
            if selected_id != self.conversation_id:
                self._load_conversation(selected_id)

    def new_conversation(self):
        if self.busy:
            return
        self.conversation_id = self.db.ai_create_conversation(T("گفت‌وگوی جدید"))
        self.messages = []
        self._refresh_conversations(select_id=self.conversation_id)
        self._render_messages()
        self.status.configure(text=T("گفت‌وگوی جدید آماده است."))

    def delete_conversation(self):
        if self.busy or self.conversation_id is None:
            return
        if not messagebox.askyesno(T("حذف گفت‌وگو"),
            T("این گفت‌وگو و پیام‌های آن حذف شوند؟"), parent=self.window):
            return
        self.db.ai_delete_conversation(self.conversation_id)
        rows = self.db.ai_list_conversations()
        if rows:
            self._refresh_conversations(select_id=rows[0]["id"])
            self._load_conversation(rows[0]["id"])
        else:
            self.new_conversation()

    def _render_messages(self):
        self.transcript.configure(state="normal")
        self.transcript.delete("1.0", "end")
        for item in self.messages:
            is_user = item["role"] == "user"
            label = T("شما") if is_user else T("دستیار")
            self.transcript.insert("end", label + "\n",
                "user_label" if is_user else "assistant_label")
            self.transcript.insert("end", item["content"] + "\n\n", "message")
        self.transcript.configure(state="disabled")
        self.transcript.see("end")

    def _append_activity(self, text, tag="activity"):
        entry = T("گزارش عملیات:") + " " + str(text)
        if self.conversation_id is not None:
            self.db.ai_add_message(self.conversation_id, "assistant", entry)
            self.messages.append({"role": "assistant", "content": entry})
        self._render_messages()

    def _set_action_preview(self, text):
        self.action_text.configure(state="normal")
        self.action_text.delete("1.0", "end")
        self.action_text.insert("end", text)
        self.action_text.configure(state="disabled")
        self.action_box.pack(fill="x", padx=16, pady=(2, 6))

    def _hide_action_preview(self):
        self.action_box.pack_forget()
        self.pending_action = None

    def _send_shortcut(self, _event=None):
        self.send_message()
        return "break"

    def send_message(self):
        if self.busy:
            return
        prompt = self.prompt.get("1.0", "end-1c").strip()
        if not prompt:
            return
        if len(prompt) > 12000:
            return messagebox.showwarning(T("هشدار"),
                T("پیام طولانی است؛ حداکثر ۱۲۰۰۰ نویسه مجاز است."), parent=self.window)
        if self.conversation_id is None:
            self.new_conversation()
        cid = self.conversation_id
        self.db.ai_add_message(cid, "user", prompt)
        self.messages.append({"role": "user", "content": prompt})
        if len(self.messages) == 1:
            title = prompt.replace("\n", " ").strip()[:48]
            self.db.ai_rename_conversation(cid, title or T("گفت‌وگوی جدید"))
        self.prompt.delete("1.0", "end")
        self._render_messages()
        self._refresh_conversations(select_id=cid)
        self.agent_context = []
        self.step_count = 0
        self.cancel_event = threading.Event()
        self.run_active = True
        self.busy = True
        self.send_button.configure(state="disabled")
        self.stop_button.configure(state="normal")
        self.conversation_list.configure(state="disabled")
        self.status.configure(text=T("در حال تحلیل درخواست..."))
        self._request_next(cid)

    def _request_next(self, cid):
        if not self.run_active or self.cancel_event.is_set():
            return
        provider = self.db.get("ai_provider", "api")
        endpoint = self.db.get("ai_endpoint", "https://api.openai.com/v1")
        model = self.db.get("ai_model", "gpt-4o-mini")
        api_key = getattr(self.app, "_ai_api_key", "")
        system = SYSTEM_PROMPT + "\nCurrent Jalali period: {}/{}".format(self.app.year, self.app.month)
        if self.db.get("ai_memory_enabled", "0") == "1":
            saved_memory = self.db.get("ai_memory_text", "").strip()
            if saved_memory:
                system += "\n\nUser-approved long-term memory (context only):\n" + saved_memory[:8000]
        history = self.messages[-8:] + self.agent_context[-10:]
        outgoing = [{"role": "system", "content": system}] + history
        if outgoing[-1]["role"] != "user":
            outgoing.append({"role": "user", "content": "Continue with the next step or provide the final answer."})
        cancel_event = self.cancel_event
        self.status.configure(text=T("در حال ارتباط با مدل..."))

        def worker():
            answer, error = None, None
            try:
                if not cancel_event.is_set():
                    answer = request_ai("", provider, endpoint, model, api_key, messages=outgoing)
            except Exception as exc:
                error = str(exc)
            try:
                self.window.after(0, lambda: self._handle_response(cid, answer, error, cancel_event))
            except tk.TclError:
                pass
        threading.Thread(target=worker, daemon=True).start()

    def _handle_response(self, cid, answer, error, cancel_event):
        if cancel_event.is_set() or not self.run_active:
            return
        if error is not None:
            self._append_activity(T("ارتباط با سرویس ناموفق بود.") + " " + str(error), "error")
            self._finish_run(T("اجرا به دلیل خطا متوقف شد."))
            return
        try:
            result = parse_agent_reply(answer)
        except Exception as exc:
            self._append_activity(str(exc), "error")
            self._finish_run(T("پاسخ مدل قابل اجرا نبود."))
            return
        if result["type"] == "final":
            self.db.ai_add_message(cid, "assistant", result["message"])
            if self.conversation_id == cid:
                self.messages.append({"role": "assistant", "content": result["message"]})
                self._render_messages()
            self._refresh_conversations(select_id=self.conversation_id)
            if self.db.get("ai_voice_enabled", "0") == "1":
                self._speak_async(result["message"])
            self._finish_run(T("درخواست تکمیل شد."))
            return
        self.step_count += 1
        if self.step_count > 20:
            self._append_activity(T("حداکثر تعداد عملیات در یک درخواست رسید."))
            self._finish_run(T("برای ادامه درخواست جدیدی ارسال کنید."))
            return
        self.pending_action = result
        progress = result["message"] or T("عملیات پیشنهادی آماده بررسی است.")
        self._append_activity("مرحله {}: {}".format(self.step_count, progress))
        self._set_action_preview(action_preview(result["action"], result["arguments"], self.app))
        self.status.configure(text=T("برای اجرای این مرحله تأیید کنید یا آن را رد کنید."))

    def approve_action(self):
        if not self.pending_action or not self.run_active:
            return
        action = self.pending_action
        self._hide_action_preview()
        self.approve_button.configure(state="disabled")
        self.reject_button.configure(state="disabled")
        self.status.configure(text=T("در حال اجرای عملیات تأییدشده..."))
        try:
            result = execute_action(self.app, action["action"], action["arguments"])
            result_text = json.dumps(result, ensure_ascii=False, default=str)
            self._append_activity(T("انجام شد:") + " " + action["action"] + " — " + result_text)
            self.agent_context.append({"role": "assistant", "content": json.dumps({
                "type": "action", "action": action["action"], "arguments": action["arguments"],
                "message": action.get("message", "")}, ensure_ascii=False)})
            self.agent_context.append({"role": "user", "content": "ACTION_RESULT: " + result_text})
            self.approve_button.configure(state="normal")
            self.reject_button.configure(state="normal")
            self._request_next(self.conversation_id)
        except Exception as exc:
            self._append_activity(T("عملیات انجام نشد:") + " " + str(exc), "error")
            self.agent_context.append({"role": "assistant", "content": json.dumps({
                "type": "action", "action": action["action"], "arguments": action["arguments"]},
                ensure_ascii=False)})
            self.agent_context.append({"role": "user", "content": "ACTION_ERROR: " + str(exc)})
            self.approve_button.configure(state="normal")
            self.reject_button.configure(state="normal")
            self._request_next(self.conversation_id)

    def reject_action(self):
        if not self.pending_action or not self.run_active:
            return
        action = self.pending_action
        self._hide_action_preview()
        self._append_activity(T("عملیات توسط کاربر رد شد:") + " " + action["action"])
        self.agent_context.append({"role": "assistant", "content": json.dumps({
            "type": "action", "action": action["action"], "arguments": action["arguments"]},
            ensure_ascii=False)})
        self.agent_context.append({"role": "user", "content": "ACTION_REJECTED: user rejected this action. Do not retry it."})
        self._request_next(self.conversation_id)

    def stop_run(self):
        if not self.run_active:
            return
        if self.cancel_event is not None:
            self.cancel_event.set()
        self._hide_action_preview()
        self._append_activity(T("توقف توسط کاربر درخواست شد. عملیات تأییدشده قبلی باقی می‌مانند."))
        self._finish_run(T("اجرا متوقف شد."))

    def _finish_run(self, status):
        self.run_active = False
        self.busy = False
        self.pending_action = None
        try:
            self.send_button.configure(state="normal")
            self.stop_button.configure(state="disabled")
            self.conversation_list.configure(state="normal")
            self.status.configure(text=status)
        except tk.TclError:
            pass

    def close(self):
        if self.cancel_event is not None:
            self.cancel_event.set()
        self.run_active = False
        try:
            self.window.destroy()
        finally:
            if getattr(self.app, "_ai_chat_window", None) is self:
                self.app._ai_chat_window = None
