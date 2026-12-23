import gdstk, numpy
from fab2 import ASML_DOT53B, ASML_SPM53B, ASML_VSPM157B, ASML_SPM11B
import pandas as pd

def main(process,priority,layer_no,key_type,boundary,file_n,date):
    ## DOT53B/SPM53B/SPM11B/VSPM157B
    fn=(str(file_n))
    #fn=(str(file_n[-2]))
    key_names = process+"_PHOTOKEY_"+date
    xtop_cell = process +'_'+fn+'_X_'+str(date)
    ytop_cell = process +'_'+fn+'_Y_'+str(date)
    xlib = gdstk.Library() ## lib 생성
    ylib = gdstk.Library() ## lib 생성
    xcell = xlib.new_cell(xtop_cell) ## cell 생성
    ycell = ylib.new_cell(ytop_cell) ## cell 생성

    data = {'priority':priority,'layer_no':layer_no,'key_type':key_type,'boundary':boundary}
    df = pd.DataFrame(data)
    df_sort = df.sort_values('priority')  ## sort by priority
    rect_x = 0
    x_max = 0 ## External_X_Max 생성
    for i in range(0,len(df_sort)) :
        PRIORITY = df_sort.iloc[i,0]
        LAYER_NO = df_sort.iloc[i,1]
        KEY_TYPE = df_sort.iloc[i,2]
        BOUNDARY = df_sort.iloc[i,3]
        if KEY_TYPE.split('_')[0] =="DOT53B":
            res = ASML_DOT53B.generate(int(PRIORITY),int(LAYER_NO),KEY_TYPE,BOUNDARY)
            xlib.add(res)
            ylib.add(res) 
        elif KEY_TYPE.split('_')[0] =="SPM53B":
            res = ASML_SPM53B.generate(int(PRIORITY),int(LAYER_NO),KEY_TYPE,BOUNDARY)
            xlib.add(res)
            ylib.add(res) 
        elif KEY_TYPE.split('_')[0] =="VSPM157B":
            res = ASML_VSPM157B.generate(int(PRIORITY),int(LAYER_NO),KEY_TYPE,BOUNDARY)
            xlib.add(res)
            ylib.add(res) 
        elif KEY_TYPE.split('_')[0] =="SPM11B":
            res = ASML_SPM11B.generate(int(PRIORITY),int(LAYER_NO),KEY_TYPE,BOUNDARY)
            xlib.add(res)
            ylib.add(res)        
        pro_now = int(PRIORITY)
        main_x = int(KEY_TYPE.split('_')[1])
        main_y = int(KEY_TYPE.split('_')[2])

        ## cell.add(gdstk.Reference(res,(x,0)))
        if i == 0 :  ## 첫번째 셀 배치 0,0 부터
            pro_bak = pro_now
            xcell.add(gdstk.Reference(res,(main_x,main_y),rotation=numpy.pi))
            ycell.add(gdstk.Reference(res,(main_y,0),rotation=numpy.pi/2))
            bk_bound = int(KEY_TYPE.split('_')[1])
            x_hot = int(main_x)/2   ## External_X_hotspot
            y_hot = int(main_y)/2   ## External_Y_hotspot
            y_max = int(main_y)     ## External_Y_Max
            x_max = main_x          ## External_X_Max
        else:
            if pro_bak == pro_now :
                rect_x = rect_x
                x_max = x_max
            else :
                pro_bak = pro_now
                rect_x = main_x + rect_x
                x_max = x_max + main_x
            xcell.add(gdstk.Reference(res,(rect_x+main_x,main_y),rotation=numpy.pi))
            ycell.add(gdstk.Reference(res,(main_y,rect_x),rotation=numpy.pi/2))      
    xoutput_name = "./fab2/f2_gdsout/" + key_names+"/"+ xtop_cell + ".gds"
    youtput_name = "./fab2/f2_gdsout/" + key_names+"/"+ ytop_cell + ".gds"
    xlib.write_gds(xoutput_name)
    ylib.write_gds(youtput_name)

    pro = process.split('_')
    out = "./fab2/f2_gdsout/"+key_names+"/"+key_names+"/"+xtop_cell+'.'+fn+'_x'
    with open (out,"w")as f:
        f.write("File_Type\t\t\t \"GDS\"\n")
        f.write("Hotspot_Name\t\t\t \"1\"\n")
        f.write("Hotspot_X\t\t\t \"%s\"\n" %(x_hot))
        f.write("Hotspot_Y\t\t\t \"%s\"\n" %(y_hot)) 
        f.write("Hotspot_End\n")
        f.write("Version\t\t\t\t 9\n")
        f.write("File\t\t\t\t \"$STD_KEY/%s/%s/%s.gds\"\n" %(pro[0],key_names,xtop_cell))
        f.write("Topstr\t\t\t\t \"%s\"\n" %(xtop_cell))
        f.write("BlTopStr\t\t\t \"NONE\"\n")
        f.write("SizeLay\t\t\t\t -1\n")
        f.write("SizeDT\t\t\t\t -1\n")
        f.write("Strip\t\t\t\t 0\n")
        f.write("Missing_OK\t\t\t 0\n")
        f.write("Snap_OK\t\t\t\t 0\n")
        f.write("Inhibit_Autosize\t\t 0\n")
        f.write("X_Min\t\t\t\t \"0\"\n")
        f.write("Y_Min\t\t\t\t \"0\"\n")
        f.write("X_Max\t\t\t\t \"%s\"\n" %(x_max))
        f.write("Y_Max\t\t\t\t \"%s\"\n" %(y_max))
        f.write("SB_Ext\t\t\t\t 0\n")
        f.write("SB_File_Loc\t\t\t \"NONE\"\n")
        f.write("SB_Min_X\t\t\t 0\n")
        f.write("SB_Min_Y\t\t\t 0\n")
        f.write("SB_Max_X\t\t\t 0\n")
        f.write("SB_Max_Y\t\t\t 0\n")
        f.write("SB_Align\t\t\t \"CC\"\n")
        f.write("Comment\t\t\t\t 0\n")
        f.write("End_Processes\n")
    out2 = "./fab2/f2_gdsout/"+key_names+"/"+key_names+"/"+xtop_cell+'.'+fn+'_y'
    with open (out2,"w")as f:
        f.write("File_Type\t\t\t \"GDS\"\n")
        f.write("Hotspot_Name\t\t\t \"1\"\n")
        f.write("Hotspot_X\t\t\t \"%s\"\n" %(y_hot))
        f.write("Hotspot_Y\t\t\t \"%s\"\n" %(x_hot)) 
        f.write("Hotspot_End\n")
        f.write("Version\t\t\t\t 9\n")
        f.write("File\t\t\t\t \"$STD_KEY/%s/%s.gds\"\n" %(pro[0],ytop_cell))
        f.write("Topstr\t\t\t\t \"%s\"\n" %(ytop_cell))
        f.write("BlTopStr\t\t\t \"NONE\"\n")
        f.write("SizeLay\t\t\t\t -1\n")
        f.write("SizeDT\t\t\t\t -1\n")
        f.write("Strip\t\t\t\t 0\n")
        f.write("Missing_OK\t\t\t 0\n")
        f.write("Snap_OK\t\t\t\t 0\n")
        f.write("Inhibit_Autosize\t\t 0\n")
        f.write("X_Min\t\t\t\t 0\"\n")
        f.write("Y_Min\t\t\t\t 0\"\n")
        f.write("X_Max\t\t\t\t \"%s\"\n" %(y_max))
        f.write("Y_Max\t\t\t\t \"%s\"\n" %(x_max))
        f.write("SB_Ext\t\t\t\t 0\n")
        f.write("SB_File_Loc\t\t\t \"NONE\"\n")
        f.write("SB_Min_X\t\t\t 0\n")
        f.write("SB_Min_Y\t\t\t 0\n")
        f.write("SB_Max_X\t\t\t 0\n")
        f.write("SB_Max_Y\t\t\t 0\n")
        f.write("SB_Align\t\t\t \"CC\"\n")
        f.write("Comment\t\t\t\t 0\n")
        f.write("End_Processes\n")
    out3= "./fab2/f2_gdsout/"+key_names+"/"+key_names+"/"+key_names+'.txt'
    with open (out3,"a")as f:
        f.write("%s.gds\t%s\t%s\t0\t0\t%s\t%s\t%s\t%s\n" %(xtop_cell,fn+'_x',xtop_cell,x_max,y_max,x_hot,y_hot))
        f.write("%s.gds\t%s\t%s\t0\t0\t%s\t%s\t%s\t%s\n" %(ytop_cell,fn+'_y',ytop_cell,y_max,x_max,y_hot,x_hot))
    return xoutput_name,youtput_name

if __name__ == '__main__':
    process = "IL110S_60um"
    priority = [1,2,3,4,5]
    layer_no = [3,6,9,8,5]
    key_type = ["FIA_150_54_6_0_49_0_T","FIA_150_54_6_0_49_0_T","FIA_150_54_1_5_6_0_M","FIA_150_54_6_0_49_0_M","FIA_150_54_6_0_49_0_M"]
    boundary = [[121,63],[63],[63,121],[100,200],[23,81]]
    res = main(process,priority,layer_no,key_type,boundary)