## History ##
# 2026/04/16 - Flask 기반 웹 서비스를 Tkinter GUI로 변환 및 통합
#            - 오리지널 Tkinter 사용 로컬 실행 파일(gui_main.py) 생성
#            - 결과 파일(.tar, .txt)의 Guide 폴더 자동 복사 기능 추가
#            - fab2 패키지 내 파일 핸들 누수 수정(resource management)
#            - 리눅스(Linux) 및 macOS 호환성을 위한 크로스 플랫폼 지원 추가
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import os, glob
import shutil
import datetime
import sys
import platform
import subprocess
import warnings
import tarfile,re

# openpyxl의 Data Validation 관련 경고 무시
warnings.filterwarnings("ignore", category=UserWarning, module="openpyxl")

# 원래 실행된 위치(작업 디렉토리) 저장
ORIGINAL_CWD = os.getcwd()

# 프로젝트 루트 경로를 기준으로 작업 디렉토리 설정 및 path 추가 (EXE 호환 모드)
if getattr(sys, 'frozen', False):
    # PyInstaller 빌드 시 임시로 압축이 풀리는 폴더 경로를 BASE_DIR로 설정
    BASE_DIR = sys._MEIPASS
else:
    # 일반 스크립트 실행인 경우 스크립트 위치를 BASE_DIR로 설정
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

os.chdir(BASE_DIR)
sys.path.append(BASE_DIR)

# 필요한 서브디렉토리 자동 생성 (EXE 환경 및 상대 경로 대응)
for folder in ["upload", "fab2/text", "fab2/f2_gdsout"]:
    if not os.path.exists(folder):
        os.makedirs(folder, exist_ok=True)

def open_file_explorer(path):
    """플랫폼별 파일 탐색기 열기 함수 (크로스 플랫폼 지원)"""
    try:
        if platform.system() == "Windows":
            os.startfile(path)
        elif platform.system() == "Darwin":  # macOS
            subprocess.run(["open", path])
        else:  # Linux
            subprocess.run(["xdg-open", path])
    except Exception as e:
        print(f"탐색기 열기 실패: {e}")
try:
    from fab2 import EXCEL_TO_TEXT_SPD_NEW_r4, F2_NIKON_ASML_MERGE_SPD_NEW_r1
    from fab2 import F2_OVERLAY_MAIN_MERGE_HC18_r1, F2_OVERLAY_MAIN_MERGE_SPD_NEW_r3,F2_OVERLAY_MAIN_MERGE_STITCH_r0
except ImportError as e:
    # 실행 환경 오류 알림
    print(f"모듈 임포트 오류: {e}")

def remove_if_del(path):
    if os.path.exists(path):
        if os.path.isfile(path) or os.path.islink(path):
            os.remove(path)
        elif os.path.isdir(path):
            shutil.rmtree(path)

def custom_message(title, message, font=("Arial", 12, "bold")):
        dlg = tk.Toplevel()
        dlg.title(title)
        dlg.geometry("500x300")
        dlg.resizable(False, False)
        dlg.grab_set()  # 모달 효과
        label = tk.Label(dlg, text=message, font=font, justify="left", wraplength=380)
        label.pack(padx=20, pady=20, fill="both", expand=True)
        btn = ttk.Button(dlg, text="확인", command=dlg.destroy)
        btn.pack(pady=(0, 20))
        dlg.wait_window()

class PhotoKeyApp:
    def __init__(self, root):
        self.root = root
        self.root.title("FAB2 PHOTOKEY 제작 시스템")
        self.root.geometry("650x550")
        self.root.resizable(False, False)
        
        # 스타일 설정 (플랫폼별 폰트 대응)
        default_font = ("Malgun Gothic", 11) if platform.system() == "Windows" else ("Helvetica", 11,"bold")
        title_font = ("Malgun Gothic", 18, "bold") if platform.system() == "Windows" else ("Helvetica", 18, "bold")
        small_font = ("Malgun Gothic",11) if platform.system() == "Windows" else ("Helvetica", 11, "bold")
        
        style = ttk.Style()
        style.configure("TButton", font=default_font)
        style.configure("TLabel", font=default_font)
        
        # UI 구성
        self.default_font = default_font
        self.title_font = title_font
        self.small_font = small_font
        self.setup_ui()
        
    def setup_ui(self):
        # 상단 로고 이미지 (있는 경우)
        try:
            logo_path = os.path.join("static", "images", "logo.gif")
            if os.path.exists(logo_path):
                self.logo_img = tk.PhotoImage(file=logo_path)
                tk.Label(self.root, image=self.logo_img).pack(pady=10)
            else:
                # 로고가 없으면 텍스트로 대체
                tk.Label(self.root, text="DB HiTek", font=("Arial", 24, "bold"), fg="#00468b").pack(pady=10)
        except Exception:
            pass

        tk.Label(self.root, text="[ FAB2 PHOTOKEY 제작 시스템 ]", font=self.title_font).pack(pady=10)

        # 1. 파일 선택 프레임
        frame1 = tk.LabelFrame(self.root, text=" 1. PHOTOKEY DRAWING GUIDE 파일 첨부 ", font=self.default_font, padx=15, pady=15)
        frame1.pack(fill="x", padx=30, pady=10)

        self.file_path_var = tk.StringVar()
        tk.Entry(frame1, textvariable=self.file_path_var, width=55, font=self.small_font).pack(side="left", padx=(0, 10))
        tk.Button(frame1, text="파일 찾기", command=self.browse_file, width=10).pack(side="left")

        # 2. GDS Name 입력 프레임
        frame2 = tk.LabelFrame(self.root, text=" 2. GDS NAME (PROCESS) 입력 ", font=self.default_font, padx=15, pady=15)
        frame2.pack(fill="x", padx=30, pady=10)  
        
        self.process_var = tk.StringVar(value="BD130S_60UM")
        tk.Entry(frame2, textvariable=self.process_var, width=68, font=self.default_font).pack(pady=(0, 10))
        
        info_text = (
            "PROCESS + S/L[대문자] : BD130S_60UM\n"
            "PROCESS + S/L[대문자] + 제품군 : BD180S_60UM_SPD\n"
            "PROCESS + S/L + 제품군 + DATE : IL110S_80UM_STITCHING_261110\n"
            "GDS NAME에 'SPD' or 'NORMAL'을 쓰면 KEY 이름이 NIKON/ASML로 시작됩니다."
        )
        tk.Label(frame2, text=info_text, justify="left", font=self.small_font, fg="#555555").pack(anchor="w")

        # 하단 버튼부
        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=25)

        self.exec_btn = tk.Button(btn_frame, text="제작 시작 (Run)", command=self.run_process, 
                                  width=18, height=2, bg="#00468b", fg="white", font=self.default_font)
        self.exec_btn.pack(side="left", padx=15)
        
        tk.Button(btn_frame, text="초기화", command=self.reset_fields, 
                  width=12, height=2, font=self.default_font).pack(side="left", padx=15)

        tk.Button(btn_frame, text="종료", command=self.root.destroy, 
                  width=12, height=2, font=self.default_font).pack(side="left", padx=15)

        # 상태 표시줄
        self.status_var = tk.StringVar(value="준비됨")
        status_bar = tk.Label(self.root, textvariable=self.status_var, bd=1, relief=tk.SUNKEN, anchor="w", padx=10)
        status_bar.pack(side="bottom", fill="x")

    def browse_file(self):
        filename = filedialog.askopenfilename(
            initialdir=ORIGINAL_CWD,
            title="엑셀 가이드 파일 선택",
            filetypes=[("Excel Files", "*.xlsx *.xlsm"), ("All Files", "*.*")]
        )
        if filename:
            self.file_path_var.set(filename)
            self.status_var.set(f"파일 선택됨: {os.path.basename(filename)}")
            # 파일명에서 process 부분 추출
            base_name = os.path.basename(filename)
            name_without_ext = os.path.splitext(base_name)[0]
            # 정규식 패턴: Photokey_Autodrawing_Guide_ + (중간 문자열) + _날짜(6자리 숫자)
            pattern = r"^Photokey_Autodrawing_Guide_(.+)_(\d{6})"
            match = re.match(pattern, name_without_ext)
            process_str = None
            if match:
                process_str = match.group(1).upper()  # 중간 문자열 추출
                self.process_var.set(process_str)
            else:
                # 패턴에 맞지 않으면 기본값 유지 또는 빈 문자열로 설정
                self.process_var.set("BD130S_60UM")

    def reset_fields(self):
        self.file_path_var.set("")
        self.process_var.set("BD130S_60UM")
        self.status_var.set("초기화됨")

    def run_process(self):
        file_path = self.file_path_var.get()
        process = self.process_var.get()
        match = re.search(r'_(\d{6})$', process)
        if match:
            date = match.group(1)  # _뒤 숫자6자리
            process = process[:match.start()]  # _숫자6자리 부분 제거
        else:
            date = datetime.datetime.now().strftime("%y%m%d")

        if not file_path or not os.path.exists(file_path):
            messagebox.showerror("입력 오류", "PHOTOKEY 가이드 파일을 선택해 주세요.")
            return

        if not process.strip():
            messagebox.showerror("입력 오류", "GDS NAME(PROCESS)을 입력해 주세요.")
            return

        # 버튼 비활성화 (중복 실행 방지)
        self.exec_btn.config(state="disabled")
        if hasattr(self, 'status_var') and self.status_var is not None:
            self.status_var.set("처리 중... 잠시만 기다려 주세요.")
        if hasattr(self, 'root') and self.root is not None:
            self.root.update_idletasks()
        try:
            # 1. 업로드 폴더 준비 및 파일 복사
            upload_dir = "upload"
            if not os.path.exists(upload_dir):
                os.makedirs(upload_dir)
            
            file_name = os.path.basename(file_path)
            upload_path = os.path.join(upload_dir, file_name)
            
            # 원본과 대상이 다른 경우에만 복사 진행 (WinError 32 방지)
            if os.path.abspath(file_path) != os.path.abspath(upload_path):
                shutil.copy2(file_path, upload_path)

            # 프로그램 수행 중 중단시 기존 Text file 삭제 후 시작
            text_path = './fab2/text/*txt'
            files = glob.glob(text_path)
            if files:
                for path_file in files:
                    try:
                        os.remove(path_file)
                    except Exception:
                        pass
            
            # 2. 기존 Flask 서버 로직 실행
            # EXCEL_TO_TEXT 실행
            EXCEL_TO_TEXT_SPD_NEW_r4.photokey_files(file_name, process)
            
            # 프로세스 명에 따른 오버레이 병합 로직
            if ('HC18' in process) or ('BD13' in process):
                F2_OVERLAY_MAIN_MERGE_HC18_r1.main(process,date)
            elif 'STITCHING' in process:
                F2_OVERLAY_MAIN_MERGE_STITCH_r0.main(process,date)
            else:
                F2_OVERLAY_MAIN_MERGE_SPD_NEW_r3.main(process,date)
            # 최종 NIKON/ASML 병합 및 결과 파일 생성
            out_file = F2_NIKON_ASML_MERGE_SPD_NEW_r1.main(process,date)
            
            # 3. 결과 파일을 프로그램 실행 위치(루트)로 복사 (사용자 요청 사항)
            result_files = []
            target_dir = os.path.dirname(file_path)

            def extract_tar(tar_path, extract_to):
                try:
                    with tarfile.open(tar_path, "r") as tar:
                        members = tar.getmembers()
                        top_level_dirs = set()

                        # 최상위 폴더명 수집
                        for member in members:
                            if member.name.count('/') > 0:
                                top_dir = member.name.split('/')[0]
                                top_level_dirs.add(top_dir)
                            else:
                                top_level_dirs.add('')
                        if len(top_level_dirs) == 1 and '' not in top_level_dirs:
                            top_dir = list(top_level_dirs)[0]
                            for member in members:
                                original_name = member.name
                                if original_name.startswith(top_dir + '/'):
                                    member.name = original_name[len(top_dir)+1:]
                                else:
                                    member.name = original_name
                                if member.name:  # 빈 문자열이면 skip
                                    tar.extract(member, path=extract_to)
                        else:
                            # 여러 최상위 폴더가 있거나 파일이 섞여있으면 전체 추출
                            tar.extractall(path=extract_to)
                    return True
                except Exception as e:
                    print(f"tar 압축 해제 실패: {e}")
                    return False

            if out_file and os.path.exists(out_file):
                # .tar 파일 복사
                target_out_file = os.path.join(target_dir, os.path.basename(out_file))
                remove_if_del(target_out_file)
                shutil.copy2(out_file, target_dir)
                result_files.append(os.path.basename(out_file))

                # tar 압축 해제 (복사한 위치 기준)
                copied_tar_path = target_out_file
                extract_dir = os.path.join(target_dir, os.path.splitext(os.path.basename(out_file))[0])
                # 추출 폴더도 이미 있으면 삭제 후 생성
                remove_if_del(extract_dir)
                os.makedirs(extract_dir, exist_ok=True)
                if extract_tar(copied_tar_path, extract_dir):
                    self.status_var.set(f"압축 해제 완료: {extract_dir}")
                
                # 대응하는 .txt 파일도 복사 (있다면)
                txt_file = out_file.replace(".tar", ".txt")
                if os.path.exists(txt_file):
                    target_txt_file = os.path.join(target_dir, os.path.basename(txt_file))
                    remove_if_del(target_txt_file)
                    shutil.copy2(txt_file, target_dir)
                    result_files.append(os.path.basename(txt_file))

                # HC18 등의 특별 케이스 (SPD 결과물이 추가로 있는 경우)
                if 'HC18' in process and not process.endswith('_SPD'):
                    spd_process = process + "_SPD"
                    # F2_NIKON_ASML_MERGE_SPD_NEW_r1 내부 로직에 따른 파일명 추측
                    #date_str = datetime.datetime.now().strftime("%y%m%d")
                    spd_out_file = f"./fab2/f2_gdsout/{spd_process}_PHOTOKEY_{date}.tar"
                    if os.path.exists(spd_out_file):
                        target_spd_out_file = os.path.join(target_dir, os.path.basename(spd_out_file))
                        remove_if_del(target_spd_out_file)
                        shutil.copy2(spd_out_file, target_dir)
                        result_files.append(os.path.basename(spd_out_file))
                        # tar 압축 해제
                        copied_spd_tar_path = os.path.join(target_dir, os.path.basename(spd_out_file))
                        spd_extract_dir = os.path.join(target_dir, os.path.splitext(os.path.basename(spd_out_file))[0])
                        remove_if_del(spd_extract_dir)
                        os.makedirs(spd_extract_dir, exist_ok=True)
                        if extract_tar(copied_spd_tar_path, spd_extract_dir):
                            self.status_var.set(f"SPD 압축 해제 완료: {spd_extract_dir}")
                        
                        spd_txt_file = spd_out_file.replace(".tar", ".txt")
                        if os.path.exists(spd_txt_file):
                            target_spd_txt_file = os.path.join(target_dir, os.path.basename(spd_txt_file))
                            remove_if_del(target_spd_txt_file)
                            shutil.copy2(spd_txt_file, target_dir)
                            result_files.append(os.path.basename(spd_txt_file))

            # 4. 결과 확인 및 알림
            if result_files:
                self.status_var.set("완료: 결과 파일이 GUIDE File 위치로 복사되었습니다.")
                files_str = "\n".join(result_files)
                msg = f"PHOTOKEY 제작이 완료되었습니다!\n결과 파일은 GUIDE File 위치로 복사되었습니다.\n\n[생성 파일]\n{files_str}"
                custom_message("성공",msg)
                # 실행 폴더 열기 (크로스 플랫폼 지원)
                open_file_explorer(target_dir)
            else:
                self.status_var.set("오류: 결과 파일을 찾을 수 없습니다.")
                messagebox.showwarning("완료 확인 불가", "로직 수행은 끝났으나 결과 파일(.tar)을 찾을 수 없습니다.")

        except Exception as e:
            self.status_var.set("오류 발생")
            messagebox.showerror("실행 오류", f"처리 중 오류가 발생했습니다:\n{str(e)}")
        
        finally:
            self.exec_btn.config(state="normal")

if __name__ == "__main__":
    root = tk.Tk()
    app = PhotoKeyApp(root)
    root.mainloop()