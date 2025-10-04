import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import os
from PIL import Image
import fitz  # PyMuPDF
import threading

class PDFToJPGConverter:
    def __init__(self, root):
        self.root = root
        self.root.title("PDF to JPG コンバーター")
        self.root.geometry("600x500")
        self.root.resizable(False, False)
        
        # 変数の初期化
        self.pdf_file_path = tk.StringVar()
        self.output_folder = tk.StringVar()
        self.output_filename = tk.StringVar()
        self.dpi = tk.IntVar(value=300)
        
        self.setup_ui()
        
    def setup_ui(self):
        # メインフレーム
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # タイトル
        title_label = ttk.Label(main_frame, text="PDF to JPG コンバーター", 
                               font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # PDFファイル選択
        ttk.Label(main_frame, text="PDFファイル:").grid(row=1, column=0, sticky=tk.W, pady=5)
        ttk.Entry(main_frame, textvariable=self.pdf_file_path, width=50, state="readonly").grid(row=1, column=1, padx=(10, 5), pady=5)
        ttk.Button(main_frame, text="参照", command=self.select_pdf_file).grid(row=1, column=2, pady=5)
        
        # 出力フォルダ選択
        ttk.Label(main_frame, text="保存先フォルダ:").grid(row=2, column=0, sticky=tk.W, pady=5)
        ttk.Entry(main_frame, textvariable=self.output_folder, width=50, state="readonly").grid(row=2, column=1, padx=(10, 5), pady=5)
        ttk.Button(main_frame, text="参照", command=self.select_output_folder).grid(row=2, column=2, pady=5)
        
        # 出力ファイル名
        ttk.Label(main_frame, text="出力ファイル名:").grid(row=3, column=0, sticky=tk.W, pady=5)
        ttk.Entry(main_frame, textvariable=self.output_filename, width=30).grid(row=3, column=1, sticky=tk.W, padx=(10, 5), pady=5)
        ttk.Label(main_frame, text=".jpg").grid(row=3, column=1, sticky=tk.W, padx=(200, 0), pady=5)
        
        # DPI設定
        ttk.Label(main_frame, text="解像度 (DPI):").grid(row=4, column=0, sticky=tk.W, pady=5)
        dpi_frame = ttk.Frame(main_frame)
        dpi_frame.grid(row=4, column=1, sticky=tk.W, padx=(10, 0), pady=5)
        ttk.Scale(dpi_frame, from_=150, to=600, variable=self.dpi, orient=tk.HORIZONTAL, length=200).pack(side=tk.LEFT)
        ttk.Label(dpi_frame, textvariable=self.dpi).pack(side=tk.LEFT, padx=(10, 0))
        
        # 変換ボタン
        self.convert_button = ttk.Button(main_frame, text="変換開始", command=self.start_conversion)
        self.convert_button.grid(row=5, column=1, pady=20)
        
        # プログレスバー
        self.progress = ttk.Progressbar(main_frame, mode='indeterminate')
        self.progress.grid(row=6, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=10)
        
        # ステータスラベル
        self.status_label = ttk.Label(main_frame, text="PDFファイルを選択してください")
        self.status_label.grid(row=7, column=0, columnspan=3, pady=5)
        
        # ログテキストエリア
        log_frame = ttk.LabelFrame(main_frame, text="ログ", padding="5")
        log_frame.grid(row=8, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=10)
        
        self.log_text = tk.Text(log_frame, height=10, width=70)
        scrollbar = ttk.Scrollbar(log_frame, orient=tk.VERTICAL, command=self.log_text.yview)
        self.log_text.configure(yscrollcommand=scrollbar.set)
        
        self.log_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # グリッドの重み設定
        main_frame.columnconfigure(1, weight=1)
        log_frame.columnconfigure(0, weight=1)
        log_frame.rowconfigure(0, weight=1)
        
    def select_pdf_file(self):
        file_path = filedialog.askopenfilename(
            title="PDFファイルを選択",
            filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")]
        )
        if file_path:
            self.pdf_file_path.set(file_path)
            # デフォルトの出力ファイル名を設定
            base_name = os.path.splitext(os.path.basename(file_path))[0]
            self.output_filename.set(base_name)
            self.log_message(f"PDFファイルを選択しました: {os.path.basename(file_path)}")
            
    def select_output_folder(self):
        folder_path = filedialog.askdirectory(title="保存先フォルダを選択")
        if folder_path:
            self.output_folder.set(folder_path)
            self.log_message(f"保存先フォルダを選択しました: {folder_path}")
            
    def log_message(self, message):
        self.log_text.insert(tk.END, f"{message}\n")
        self.log_text.see(tk.END)
        self.root.update_idletasks()
        
    def start_conversion(self):
        if not self.pdf_file_path.get():
            messagebox.showerror("エラー", "PDFファイルを選択してください")
            return
            
        if not self.output_folder.get():
            messagebox.showerror("エラー", "保存先フォルダを選択してください")
            return
            
        if not self.output_filename.get():
            messagebox.showerror("エラー", "出力ファイル名を入力してください")
            return
            
        # 変換を別スレッドで実行
        self.convert_button.config(state="disabled")
        self.progress.start()
        self.status_label.config(text="変換中...")
        
        thread = threading.Thread(target=self.convert_pdf_to_jpg)
        thread.daemon = True
        thread.start()
        
    def convert_pdf_to_jpg(self):
        try:
            # PDFファイルを開く
            pdf_document = fitz.open(self.pdf_file_path.get())
            total_pages = len(pdf_document)
            
            self.log_message(f"PDFページ数: {total_pages}")
            self.log_message(f"解像度: {self.dpi.get()} DPI")
            
            # 各ページをJPGに変換
            for page_num in range(total_pages):
                page = pdf_document[page_num]
                
                # ページを画像に変換
                mat = fitz.Matrix(self.dpi.get()/72, self.dpi.get()/72)
                pix = page.get_pixmap(matrix=mat)
                img_data = pix.tobytes("png")
                
                # PIL Imageに変換
                img = Image.open(io.BytesIO(img_data))
                
                # ファイル名を生成
                if total_pages == 1:
                    filename = f"{self.output_filename.get()}.jpg"
                else:
                    filename = f"{self.output_filename.get()}_page_{page_num + 1}.jpg"
                
                output_path = os.path.join(self.output_folder.get(), filename)
                
                # JPGとして保存
                img.convert('RGB').save(output_path, 'JPEG', quality=95)
                
                self.log_message(f"ページ {page_num + 1}/{total_pages} を保存: {filename}")
            
            pdf_document.close()
            
            # 完了メッセージ
            self.root.after(0, self.conversion_complete, total_pages)
            
        except Exception as e:
            self.root.after(0, self.conversion_error, str(e))
            
    def conversion_complete(self, total_pages):
        self.progress.stop()
        self.convert_button.config(state="normal")
        self.status_label.config(text="変換完了")
        self.log_message(f"変換が完了しました。{total_pages}ページを変換しました。")
        messagebox.showinfo("完了", f"変換が完了しました。\n{total_pages}ページを変換しました。")
        
    def conversion_error(self, error_message):
        self.progress.stop()
        self.convert_button.config(state="normal")
        self.status_label.config(text="変換エラー")
        self.log_message(f"エラー: {error_message}")
        messagebox.showerror("エラー", f"変換中にエラーが発生しました:\n{error_message}")

def main():
    root = tk.Tk()
    app = PDFToJPGConverter(root)
    root.mainloop()

if __name__ == "__main__":
    import io
    main()
