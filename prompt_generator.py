import customtkinter as ctk
import pyperclip
from tkinter import messagebox

class PromptGeneratorApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # 키네틱 타이포그래피 색상 테마
        self.BLACK = "#000000"
        self.WHITE = "#FFFFFF"
        self.RED = "#FF0000"
        self.ROYAL_BLUE = "#0048BA"
        self.DARK_GRAY = "#111111"
        self.MID_GRAY = "#222222"

        # 윈도우 설정
        self.title("AI PROMPT GENERATOR")
        self.geometry("900x750")
        self.configure(fg_color=self.BLACK)

        ctk.set_appearance_mode("dark")

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.current_screen = None

        # 애니메이션 상태
        self._anim_id = None
        self._typing_index = 0
        self._blink_state = True
        self._pulse_step = 0

        self.show_welcome_screen()

    def cancel_animations(self):
        if self._anim_id:
            self.after_cancel(self._anim_id)
            self._anim_id = None

    # ────────────────────────────── 웰컴 화면 ──────────────────────────────

    def show_welcome_screen(self):
        self.cancel_animations()
        if self.current_screen:
            self.current_screen.destroy()

        self.current_screen = ctk.CTkFrame(self, fg_color=self.BLACK, corner_radius=0)
        self.current_screen.grid(row=0, column=0, sticky="nsew")
        self.current_screen.grid_columnconfigure(0, weight=1)
        self.current_screen.grid_rowconfigure(0, weight=1)

        center_frame = ctk.CTkFrame(self.current_screen, fg_color="transparent")
        center_frame.grid(row=0, column=0)

        # 상단 레드 액센트 바
        accent_bar = ctk.CTkFrame(center_frame, fg_color=self.RED, height=4, corner_radius=0)
        accent_bar.pack(fill="x", pady=(0, 30))

        # 타이핑 애니메이션 타이틀
        self._title_label = ctk.CTkLabel(
            center_frame,
            text="",
            font=ctk.CTkFont(family="Courier New", size=52, weight="bold"),
            text_color=self.WHITE
        )
        self._title_label.pack(pady=(0, 8))

        # 블루 서브타이틀
        self._subtitle_label = ctk.CTkLabel(
            center_frame,
            text="",
            font=ctk.CTkFont(family="Courier New", size=16, weight="bold"),
            text_color=self.ROYAL_BLUE
        )
        self._subtitle_label.pack(pady=(0, 40))

        # 설명
        description = ctk.CTkLabel(
            center_frame,
            text="MOTION GRAPHICS STUDIO  ·  INTERACTIVE DESIGN AGENCY\n원하는 결과를 위한 완벽한 AI 프롬프트를 설계하세요.",
            font=ctk.CTkFont(size=13),
            text_color="#888888",
            justify="center"
        )
        description.pack(pady=(0, 50))

        # 시작 버튼 (펄스 효과)
        self._start_btn = ctk.CTkButton(
            center_frame,
            text="▶  START",
            command=self.show_main_screen,
            font=ctk.CTkFont(family="Courier New", size=20, weight="bold"),
            height=64,
            width=300,
            corner_radius=0,
            fg_color=self.RED,
            hover_color="#CC0000",
            text_color=self.WHITE,
            border_width=0
        )
        self._start_btn.pack()

        # 하단 블루 바
        bottom_bar = ctk.CTkFrame(center_frame, fg_color=self.ROYAL_BLUE, height=4, corner_radius=0)
        bottom_bar.pack(fill="x", pady=(30, 0))

        # 타이핑 애니메이션 시작
        self._full_title = "AI PROMPT GENERATOR"
        self._full_subtitle = "KINETIC TYPOGRAPHY EDITION"
        self._typing_index = 0
        self._animate_typing()

    def _animate_typing(self):
        # 타이틀 타이핑
        if self._typing_index <= len(self._full_title):
            self._title_label.configure(text=self._full_title[:self._typing_index] + "█")
            self._typing_index += 1
            self._anim_id = self.after(60, self._animate_typing)
        else:
            self._title_label.configure(text=self._full_title)
            self._sub_index = 0
            self._anim_id = self.after(200, self._animate_subtitle)

    def _animate_subtitle(self):
        if self._sub_index <= len(self._full_subtitle):
            self._subtitle_label.configure(text=self._full_subtitle[:self._sub_index] + "▌")
            self._sub_index += 1
            self._anim_id = self.after(50, self._animate_subtitle)
        else:
            self._subtitle_label.configure(text=self._full_subtitle)
            self._anim_id = self.after(500, self._pulse_button)

    def _pulse_button(self):
        colors = [self.RED, "#CC0000", "#FF3333", "#CC0000", self.RED]
        if not self.current_screen or not self.current_screen.winfo_exists():
            return
        try:
            color = colors[self._pulse_step % len(colors)]
            self._start_btn.configure(fg_color=color)
            self._pulse_step += 1
            self._anim_id = self.after(300, self._pulse_button)
        except Exception:
            pass

    # ────────────────────────────── 메인 화면 ──────────────────────────────

    def show_main_screen(self):
        self.cancel_animations()
        if self.current_screen:
            self.current_screen.destroy()

        self.current_screen = ctk.CTkFrame(self, fg_color=self.BLACK, corner_radius=0)
        self.current_screen.grid(row=0, column=0, sticky="nsew", padx=0, pady=0)
        self.current_screen.grid_columnconfigure(0, weight=1)
        self.current_screen.grid_rowconfigure(1, weight=1)

        # 헤더
        header = ctk.CTkFrame(self.current_screen, fg_color=self.DARK_GRAY, corner_radius=0, height=60)
        header.grid(row=0, column=0, sticky="ew")
        header.grid_columnconfigure(1, weight=1)
        header.grid_propagate(False)

        home_btn = ctk.CTkButton(
            header,
            text="◀  HOME",
            command=self.show_welcome_screen,
            font=ctk.CTkFont(family="Courier New", size=13, weight="bold"),
            height=36,
            width=110,
            corner_radius=0,
            fg_color=self.ROYAL_BLUE,
            hover_color="#003399",
            text_color=self.WHITE
        )
        home_btn.grid(row=0, column=0, padx=16, pady=12, sticky="w")

        header_title = ctk.CTkLabel(
            header,
            text="// AI PROMPT GENERATOR",
            font=ctk.CTkFont(family="Courier New", size=20, weight="bold"),
            text_color=self.WHITE
        )
        header_title.grid(row=0, column=1, sticky="w", padx=10)

        # 레드 헤더 하단 라인
        red_line = ctk.CTkFrame(self.current_screen, fg_color=self.RED, height=3, corner_radius=0)
        red_line.grid(row=0, column=0, sticky="sew")

        # 스크롤 가능한 메인
        self.main_frame = ctk.CTkScrollableFrame(
            self.current_screen,
            corner_radius=0,
            fg_color=self.BLACK,
            border_width=0,
            scrollbar_button_color=self.ROYAL_BLUE,
            scrollbar_button_hover_color=self.RED
        )
        self.main_frame.grid(row=1, column=0, sticky="nsew", padx=24, pady=16)
        self.main_frame.grid_columnconfigure(0, weight=1)

        self.create_widgets()

    def _section_label(self, parent, row, text):
        # 섹션 번호 + 레이블
        frame = ctk.CTkFrame(parent, fg_color="transparent")
        frame.grid(row=row, column=0, pady=(18, 4), sticky="ew")
        frame.grid_columnconfigure(1, weight=1)

        num_box = ctk.CTkFrame(frame, fg_color=self.RED, width=28, height=28, corner_radius=0)
        num_box.grid(row=0, column=0, padx=(0, 10))
        num_box.grid_propagate(False)

        lbl = ctk.CTkLabel(
            parent,
            text=text,
            font=ctk.CTkFont(family="Courier New", size=14, weight="bold"),
            text_color=self.WHITE,
            anchor="w"
        )
        lbl.grid(row=row, column=0, pady=(18, 4), sticky="ew", padx=(38, 0))

    def create_widgets(self):
        # ── 섹션 라벨 스타일 헬퍼
        def sec(row, text):
            lbl = ctk.CTkLabel(
                self.main_frame,
                text=text,
                font=ctk.CTkFont(family="Courier New", size=13, weight="bold"),
                text_color=self.RED,
                anchor="w"
            )
            lbl.grid(row=row, column=0, pady=(16, 4), sticky="ew")

        textbox_kw = dict(
            fg_color=self.MID_GRAY,
            border_color=self.ROYAL_BLUE,
            border_width=2,
            text_color=self.WHITE,
            corner_radius=0,
        )
        menu_kw = dict(
            fg_color=self.MID_GRAY,
            button_color=self.ROYAL_BLUE,
            button_hover_color="#003399",
            dropdown_fg_color=self.DARK_GRAY,
            dropdown_hover_color=self.ROYAL_BLUE,
            text_color=self.WHITE,
            corner_radius=0,
        )

        # 페이지 타이틀
        title = ctk.CTkLabel(
            self.main_frame,
            text="DESIGN YOUR PROMPT",
            font=ctk.CTkFont(family="Courier New", size=26, weight="bold"),
            text_color=self.WHITE,
            anchor="w"
        )
        title.grid(row=0, column=0, pady=(0, 4), sticky="ew")

        blue_divider = ctk.CTkFrame(self.main_frame, fg_color=self.ROYAL_BLUE, height=3, corner_radius=0)
        blue_divider.grid(row=1, column=0, sticky="ew", pady=(0, 10))

        # 1. 목적
        sec(2, "01  //  원하는 결과를 입력하세요")
        self.purpose_text = ctk.CTkTextbox(self.main_frame, height=100, **textbox_kw)
        self.purpose_text.grid(row=3, column=0, sticky="ew")

        # 2. 역할
        sec(4, "02  //  AI의 역할을 선택하세요")
        self.role_var = ctk.StringVar(value="전문가")
        role_options = ["전문가", "교사", "비즈니스 컨설턴트", "크리에이티브 작가", "기술 전문가", "사용자 정의"]
        self.role_menu = ctk.CTkOptionMenu(
            self.main_frame,
            variable=self.role_var,
            values=role_options,
            command=self.on_role_change,
            **menu_kw
        )
        self.role_menu.grid(row=5, column=0, sticky="ew")

        self.custom_role_entry = ctk.CTkEntry(
            self.main_frame,
            placeholder_text="사용자 정의 역할을 입력하세요...",
            state="disabled",
            fg_color=self.MID_GRAY,
            border_color="#444444",
            border_width=2,
            text_color=self.WHITE,
            corner_radius=0,
            placeholder_text_color="#666666"
        )
        self.custom_role_entry.grid(row=6, column=0, pady=(6, 0), sticky="ew")

        # 3. 톤
        sec(7, "03  //  응답의 톤을 선택하세요")
        self.tone_var = ctk.StringVar(value="전문적인")
        self.tone_menu = ctk.CTkOptionMenu(
            self.main_frame,
            variable=self.tone_var,
            values=["전문적인", "친근한", "공식적인", "창의적인", "간결한", "상세한"],
            **menu_kw
        )
        self.tone_menu.grid(row=8, column=0, sticky="ew")

        # 4. 출력 형식
        sec(9, "04  //  출력 형식을 선택하세요")
        self.format_var = ctk.StringVar(value="자유 형식")
        self.format_menu = ctk.CTkOptionMenu(
            self.main_frame,
            variable=self.format_var,
            values=["자유 형식", "목록", "단계별 가이드", "표", "마크다운", "JSON"],
            **menu_kw
        )
        self.format_menu.grid(row=10, column=0, sticky="ew")

        # 5. 길이
        sec(11, "05  //  응답 길이를 선택하세요")
        self.length_var = ctk.StringVar(value="보통")
        self.length_menu = ctk.CTkOptionMenu(
            self.main_frame,
            variable=self.length_var,
            values=["짧게", "보통", "길게", "매우 상세하게"],
            **menu_kw
        )
        self.length_menu.grid(row=12, column=0, sticky="ew")

        # 6. 추가 요구사항
        sec(13, "06  //  추가 요구사항 (선택사항)")
        self.additional_text = ctk.CTkTextbox(self.main_frame, height=80, **textbox_kw)
        self.additional_text.grid(row=14, column=0, sticky="ew")

        # 버튼 영역
        red_div2 = ctk.CTkFrame(self.main_frame, fg_color=self.RED, height=3, corner_radius=0)
        red_div2.grid(row=15, column=0, sticky="ew", pady=(20, 10))

        btn_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        btn_frame.grid(row=16, column=0, sticky="ew")
        btn_frame.grid_columnconfigure((0, 1), weight=1)

        self.generate_btn = ctk.CTkButton(
            btn_frame,
            text="▶  GENERATE PROMPT",
            command=self.generate_prompt,
            font=ctk.CTkFont(family="Courier New", size=15, weight="bold"),
            height=50,
            corner_radius=0,
            fg_color=self.RED,
            hover_color="#CC0000",
            text_color=self.WHITE
        )
        self.generate_btn.grid(row=0, column=0, padx=(0, 6), sticky="ew")

        reset_btn = ctk.CTkButton(
            btn_frame,
            text="↺  RESET",
            command=self.reset_fields,
            font=ctk.CTkFont(family="Courier New", size=15, weight="bold"),
            height=50,
            corner_radius=0,
            fg_color=self.MID_GRAY,
            hover_color="#333333",
            text_color="#888888",
            border_width=2,
            border_color="#444444"
        )
        reset_btn.grid(row=0, column=1, padx=(6, 0), sticky="ew")

        # 출력 영역
        out_lbl = ctk.CTkLabel(
            self.main_frame,
            text="OUTPUT  //  생성된 프롬프트",
            font=ctk.CTkFont(family="Courier New", size=13, weight="bold"),
            text_color=self.ROYAL_BLUE,
            anchor="w"
        )
        out_lbl.grid(row=17, column=0, pady=(20, 4), sticky="ew")

        self.output_text = ctk.CTkTextbox(
            self.main_frame,
            height=160,
            fg_color=self.DARK_GRAY,
            border_color=self.ROYAL_BLUE,
            border_width=2,
            text_color=self.WHITE,
            corner_radius=0,
        )
        self.output_text.grid(row=18, column=0, sticky="ew")

        copy_btn = ctk.CTkButton(
            self.main_frame,
            text="⧉  COPY TO CLIPBOARD",
            command=self.copy_to_clipboard,
            font=ctk.CTkFont(family="Courier New", size=14, weight="bold"),
            height=46,
            corner_radius=0,
            fg_color=self.ROYAL_BLUE,
            hover_color="#003399",
            text_color=self.WHITE
        )
        copy_btn.grid(row=19, column=0, pady=(8, 30), sticky="ew")

    # ────────────────────────────── 로직 ──────────────────────────────

    def on_role_change(self, choice):
        if choice == "사용자 정의":
            self.custom_role_entry.configure(state="normal", border_color=self.ROYAL_BLUE)
        else:
            self.custom_role_entry.configure(state="disabled", border_color="#444444")
            self.custom_role_entry.delete(0, 'end')

    def generate_prompt(self):
        purpose = self.purpose_text.get("1.0", "end-1c").strip()
        if not purpose:
            messagebox.showwarning("INPUT ERROR", "원하는 결과를 입력해주세요!")
            return

        role = self.role_var.get()
        if role == "사용자 정의":
            custom_role = self.custom_role_entry.get().strip()
            if custom_role:
                role = custom_role
            else:
                messagebox.showwarning("INPUT ERROR", "사용자 정의 역할을 입력해주세요!")
                return

        tone = self.tone_var.get()
        output_format = self.format_var.get()
        length = self.length_var.get()
        additional = self.additional_text.get("1.0", "end-1c").strip()

        prompt = self.build_prompt(purpose, role, tone, output_format, length, additional)

        self.output_text.delete("1.0", "end")
        # 타이핑 효과로 출력
        self._type_output(prompt, 0)

    def _type_output(self, text, index):
        if index <= len(text):
            self.output_text.delete("1.0", "end")
            self.output_text.insert("1.0", text[:index])
            if index < len(text):
                self.after(8, lambda: self._type_output(text, index + 1))

    def build_prompt(self, purpose, role, tone, output_format, length, additional):
        prompt_parts = []
        prompt_parts.append(f"당신은 {role}입니다.")
        prompt_parts.append(f"\n다음 작업을 수행해주세요:\n{purpose}")

        tone_descriptions = {
            "전문적인": "전문적이고 객관적인 톤으로",
            "친근한": "친근하고 편안한 톤으로",
            "공식적인": "공식적이고 격식있는 톤으로",
            "창의적인": "창의적이고 독창적인 톤으로",
            "간결한": "간결하고 명확한 톤으로",
            "상세한": "상세하고 구체적인 톤으로"
        }
        prompt_parts.append(f"\n{tone_descriptions.get(tone, tone)} 작성해주세요.")

        if output_format != "자유 형식":
            format_instructions = {
                "목록": "결과를 목록 형식으로 정리해주세요.",
                "단계별 가이드": "단계별 가이드 형식으로 작성해주세요.",
                "표": "표 형식으로 정리해주세요.",
                "마크다운": "마크다운 형식으로 작성해주세요.",
                "JSON": "JSON 형식으로 출력해주세요."
            }
            prompt_parts.append(format_instructions.get(output_format, ""))

        length_instructions = {
            "짧게": "간단명료하게 요약해주세요.",
            "보통": "적절한 길이로 작성해주세요.",
            "길게": "충분히 상세하게 작성해주세요.",
            "매우 상세하게": "모든 세부사항을 포함하여 매우 상세하게 작성해주세요."
        }
        prompt_parts.append(length_instructions.get(length, ""))

        if additional:
            prompt_parts.append(f"\n추가 요구사항:\n{additional}")

        return "\n".join(prompt_parts)

    def copy_to_clipboard(self):
        prompt = self.output_text.get("1.0", "end-1c").strip()
        if prompt:
            pyperclip.copy(prompt)
            messagebox.showinfo("COPIED", "프롬프트가 클립보드에 복사되었습니다!")
        else:
            messagebox.showwarning("WARNING", "복사할 프롬프트가 없습니다!")

    def reset_fields(self):
        self.purpose_text.delete("1.0", "end")
        self.additional_text.delete("1.0", "end")
        self.role_var.set("전문가")
        self.tone_var.set("전문적인")
        self.format_var.set("자유 형식")
        self.length_var.set("보통")
        self.custom_role_entry.delete(0, 'end')
        self.custom_role_entry.configure(state="disabled")
        self.output_text.delete("1.0", "end")

if __name__ == "__main__":
    app = PromptGeneratorApp()
    app.mainloop()
