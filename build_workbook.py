import csv
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.formatting.rule import CellIsRule
from openpyxl.utils import get_column_letter
ROOT=Path(__file__).resolve().parent
with (ROOT/"sku_plan.csv").open(newline="",encoding="utf-8") as f: plan=list(csv.DictReader(f))
with (ROOT/"focus_weeks.csv").open(newline="",encoding="utf-8") as f: focus=list(csv.DictReader(f))
focus_ids=[20,6,17,13,10,11,19,1]; by_id={int(r["sku_id"]):r for r in plan}
wb=Workbook(); ws=wb.active; ws.title="Plan"
ws.append(["sku_id","sku_name","category","clean_weeks","baseline_units","category_uplift","planned_weekly_units","committed_weekly_units"])
for r in plan: ws.append([int(r["sku_id"]),r["sku_name"],r["category"],int(r["clean_weeks"]),float(r["baseline_units"]),float(r["category_uplift"]),float(r["planned_weekly_units"]),int(r["committed_weekly_units"])])
ws=wb.create_sheet("Focus Weeks"); ws.append(["week_no","sku_id","sku_name","category","units_sold"])
for r in focus: ws.append([int(r["week_no"]),int(r["sku_id"]),r["sku_name"],r["category"],int(r["units_sold"])])
ws=wb.create_sheet("Category View"); ws.append(["Category","SUM planned_weekly_units","SUM committed_weekly_units","Gap (committed - planned)","Gap %"])
for i,cat in enumerate(["Dry Fruits & Gifting","Pooja & Decor","Snacks & Beverages","Sweets & Mithai"],2):
 ws.cell(i,1,cat); ws.cell(i,2,f"=SUMIF(Plan!$C$2:$C$21,A{i},Plan!$G$2:$G$21)"); ws.cell(i,3,f"=SUMIF(Plan!$C$2:$C$21,A{i},Plan!$H$2:$H$21)"); ws.cell(i,4,f"=C{i}-B{i}"); ws.cell(i,5,f"=IFERROR(D{i}/B{i},0)")
ws["A7"]="Grand Total"; ws["B7"]="=SUM(B2:B5)"; ws["C7"]="=SUM(C2:C5)"; ws["D7"]="=C7-B7"; ws["E7"]="=D7/B7"
ws=wb.create_sheet("Focus Stats"); ws.append(["sku_id","sku_name","category","n_weeks","baseline_mean","median","mean_minus_median","sd","standard_error","margin_of_error","ci_low","ci_high","category_uplift","planned_weekly_units","committed_weekly_units","planned_sd","cover_probability","status","full_cover_level","topup_units","shape_flag","Matches Part A?"])
for row,sid in enumerate(focus_ids,2):
 pos=[i for i,r in enumerate(focus,2) if int(r["sku_id"])==sid]; lo,hi=min(pos),max(pos); block=f"'Focus Weeks'!$E$${lo}:$E$${hi}"
 ws.append([sid,by_id[sid]["sku_name"],by_id[sid]["category"],f"=COUNT({block})",f"=AVERAGE({block})",f"=MEDIAN({block})",f"=E{row}-F{row}",f"=STDEV({block})",f"=H{row}/SQRT(D{row})",f"=1.96*I{row}",f"=E{row}-J{row}",f"=E{row}+J{row}",f"=VLOOKUP(A{row},Plan!$A$2:$H$21,6,FALSE)",f"=VLOOKUP(A{row},Plan!$A$2:$H$21,7,FALSE)",f"=VLOOKUP(A{row},Plan!$A$2:$H$21,8,FALSE)",f"=H{row}*M{row}",f"=NORMDIST(O{row},N{row},P{row},TRUE)",f'=IF(Q{row}>=0.8,"Covered","Top-up needed")',f"=N{row}+2*P{row}",f'=IF(R{row}="Top-up needed",ROUND(S{row}-O{row},0),0)',f'=IF(OR(G{row}>0.5*H{row},G{row}<-0.5*H{row}),"Review","OK")',f'=IF(AND(ROUND(E{row},2)=VLOOKUP(A{row},Plan!$A$2:$H$21,5,FALSE),D{row}=VLOOKUP(A{row},Plan!$A$2:$H$21,4,FALSE)),"Yes","No")'])
for sh in wb.worksheets:
 sh.freeze_panes="A2"; sh.auto_filter.ref=sh.dimensions; sh.row_dimensions[1].height=34
 for cell in sh[1]:
  cell.font=Font(bold=True,color="FFFFFF"); cell.fill=PatternFill("solid",fgColor="333F50"); cell.alignment=Alignment(wrap_text=True,vertical="center")
 for col in sh.columns:
  letter=get_column_letter(col[0].column); width=max(len(str(c.value or "")) if c.data_type!="f" else 16 for c in col); sh.column_dimensions[letter].width=min(max(width+2,12),32)
for r in range(2,6): wb["Category View"].cell(r,5).number_format="0.00%"
for r in range(2,10):
 for c in [5,6,7,8,9,10,11,12,14,15,16,19,20]: wb["Focus Stats"].cell(r,c).number_format="#,##0.00"
 wb["Focus Stats"].cell(r,17).number_format="0.00%"
wb["Focus Stats"].conditional_formatting.add("Q2:Q9",CellIsRule(operator="lessThan",formula=["0.8"],fill=PatternFill("solid",fgColor="F4CCCC")))
wb["Focus Stats"].conditional_formatting.add("Q2:Q9",CellIsRule(operator="greaterThanOrEqual",formula=["0.8"],fill=PatternFill("solid",fgColor="D9EAD3")))
wb.calculation.fullCalcOnLoad=True; wb.calculation.forceFullCalc=True; wb.calculation.calcMode="auto"
wb.save(ROOT/"zepto_festive_demand_plan.xlsx")
