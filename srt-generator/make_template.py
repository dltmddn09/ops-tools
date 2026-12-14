import sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
out = sys.argv[1] if len(sys.argv) > 1 else "srt_translation_template.xlsx"
langs = ['EN','KR','CN','TW','JP','DE','FR','ES-ES','ES-MX','PT-BR','IT','RU','TR','PL']
wb = Workbook()
ws = wb.active; ws.title = '번역'
head = ['#'] + langs + ['비고']
ws.append(head)
hf = PatternFill('solid', fgColor='1F2937'); bf = PatternFill('solid', fgColor='7F1D1D')
thin = Side(style='thin', color='BFBFBF')
for c, h in enumerate(head, 1):
    cell = ws.cell(1, c); cell.font = Font(bold=True, color='FFFFFF')
    cell.fill = bf if h == 'EN' else hf
    cell.alignment = Alignment(horizontal='center', vertical='center')
for r in range(2, 102):
    ws.cell(r, 1, r - 1).alignment = Alignment(horizontal='center', vertical='top')
    for c in range(1, len(head) + 1):
        ws.cell(r, c).border = Border(top=thin, bottom=thin, left=thin, right=thin)
        if c > 1: ws.cell(r, c).alignment = Alignment(wrap_text=True, vertical='top')
ws.column_dimensions['A'].width = 5
from openpyxl.utils import get_column_letter
for c in range(2, len(head) + 1): ws.column_dimensions[get_column_letter(c)].width = 32
ws.freeze_panes = 'B2'

g = wb.create_sheet('작성법')
rows = [
 ['다국어 SRT 생성기 번역 엑셀 작성법'], [],
 ['1', '1행(머리글)에 언어명을 적는다. 이 이름이 그대로 파일명 {lang} 자리에 들어간다.'],
 ['2', '완성 SRT와 같은 언어 열이 반드시 있어야 한다(템플릿은 EN 기준, 빨간 머리글). 이 열 문장으로 SRT 칸을 찾는다.'],
 ['3', '기준 열 문장은 완성 SRT 자막과 글자가 같아야 한다. 공백·줄바꿈·따옴표 모양·대소문자 차이는 무시한다.'],
 ['4', '행 하나 = 자막 한 칸. 한 칸이 두 줄이면 셀 안에서 Alt+Enter로 줄바꿈하면 그대로 SRT 줄바꿈이 된다.'],
 ['5', '두 행이 SRT 한 칸이면 자동으로 이어 붙인다(CJK는 띄어쓰기 없이). 한 행이 SRT 두 칸에 걸치면 오류.'],
 ['6', '안 만드는 언어는 열을 통째로 비우거나 지운다. 일부 칸만 비면 그 언어는 오류로 빠진다.'],
 ['7', '#·비고처럼 언어명이 아닌 열은 무시한다. 열 순서는 자유.'],
 ['8', '쓸 수 있는 다른 언어명: TH, VI, AR, NL, CS, HU (ID·UK·NO는 인식 안 함). ES-ES 대신 ES, 국문 대신 KR 등 별칭도 인식.'],
 [], ['예시 (번역 시트에는 이 예시를 넣지 말 것)'],
 ['#', 'EN(예시)', 'KR(예시)', 'JP(예시)'],
 ['1', 'The journey begins.', '여정이 시작된다.', '旅が始まる。'],
 ['2', 'Pywel awaits.\n(셀 안 줄바꿈 = 자막 2줄)', '파이웰이 기다린다.\n(셀 안 줄바꿈 = 자막 2줄)', 'パイウェルが待っている。\n(セル内改行)'],
]
for r in rows: g.append(r)
g['A1'].font = Font(bold=True, size=13); g['A12'].font = Font(bold=True)
for c in range(1, 5): g.cell(13, c).font = Font(bold=True)
g.column_dimensions['A'].width = 5; g.column_dimensions['B'].width = 95
g.column_dimensions['C'].width = 30; g.column_dimensions['D'].width = 30
for row in g.iter_rows():
    for cell in row: cell.alignment = Alignment(wrap_text=True, vertical='top')
wb.save(out)
print('ok', out)
