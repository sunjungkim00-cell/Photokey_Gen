## History ##
# In the case of CIS_STITCHING. - 2026/10/30
import os, gdstk, glob
from fab2 import F2_OVERLAY_BL_BR_LETTER_r1_CIS, F2_OVERLAYB_BL_BR_LETTER_r1, F2_OVERLAY_W_STITCHING_r0
from fab2 import F2_OVERLAY_SPD_LL_LR_UL_UR_LETTER_r1, F2_OVERLAY_SiC_SPD_LL_LR_UL_UR_LETTER_r1
import pandas as pd

PRIORITY  = []
OUTLAYER  = []
INLAYER   = []
KEY_TYPE  = []
BOUNDARY  = []
TEXT      = []
RETICLE_ID =[]
LAYER_NO  = []
DA_TONE   = []
SL_TONE   = []
DICER     = []
S8000     = []
OVERTYPE  = []
# CIS_BSI
BPRIORITY = []
BOUTLAYER = []
BINLAYER  = []
BKEY_TYPE = []
BOUNDARY  = []
BTEXT     = []

def split_file():
    with open('./fab2/text/input_overlay.txt', 'r', encoding='utf-8') as file:
        lines = file.readlines()
        
        count_dict = {}
        current_content = []
        output_file = None
        is_recording = False
        previous_name = None 
        
        for line in lines:
            line = line.strip()
            if line.startswith('Priority'): #'Priority'로 무시
                continue
            if line.startswith('001'): #'01'로 시작
                parts = line.split()
                if len(parts) > 1:
                    name = parts[3].split('_')[0]  # KEY_NAME
                    if name != previous_name:
                        if name not in count_dict:
                            count_dict[name] = 0 # NAME_Define
                        count_dict[name] += 1  # count+1
                        output_file = f'./fab2/text/{name}_{count_dict[name]:02d}.txt'
                        previous_name = name 
                    is_recording = True
                if not is_recording :
                    if output_file is not None and current_content:
                        with open(output_file, 'a') as out_file:
                            out_file.write('\n'.join(current_content)+'\n')
                    current_content = []  # 현재 내용 초기화 

            #'001'로 시작하지 않는 줄 현재 내용 추가
            if is_recording:
                current_content.append(line)

            #'001'로 시작하지 않는 줄 현재 내용 저장
            if not line.startswith('001') and current_content:
                with open(output_file, 'a') as out_file:
                    out_file.write('\n'.join(current_content)+'\n')
                current_content = []
                previous_name = None

        # 파일 끝내용 저장
        if output_file is not None and current_content:
            with open(output_file, 'a') as out_file:
                out_file.write('\n'.join(current_content)+'\n')

    with open('./fab2/text/1st_overlay.txt', 'r', encoding='utf-8') as file:
        lines = file.readlines()     
        count_dict = {}
        current_content = []
        output_file = None
        is_recording = False
        previous_name = None 
        
        for line in lines:
            line = line.strip()
            if line.startswith('Priority'): #'Priority'로 무시
                continue
            if line.startswith('01'): #'01'로 시작
                parts = line.split()
                if len(parts) > 1:
                    name = parts[3].split('_')[0]  # KEY_NAME
                    if name != previous_name:
                        if name not in count_dict:
                            count_dict[name] = 0 # NAME_Define
                        count_dict[name] += 1  # count+1
                        output_file = f'./fab2/text/{name}_{count_dict[name]:02d}.txt'
                        previous_name = name 
                    is_recording = True
                if not is_recording :
                    if output_file is not None and current_content:
                        with open(output_file, 'a') as out_file:
                            out_file.write('\n'.join(current_content)+'\n')
                    current_content = []  # 현재 내용 초기화 
            #'001'로 시작하지 않는 줄 현재 내용 추가
            if is_recording:
                current_content.append(line)
            #'001'로 시작하지 않는 줄 현재 내용 저장
            if not line.startswith('01') and current_content:
                with open(output_file, 'a') as out_file:
                    out_file.write('\n'.join(current_content)+'\n')
                current_content = []
                previous_name = None
        # 파일 끝내용 저장
        if output_file is not None and current_content:
            with open(output_file, 'a') as out_file:
                out_file.write('\n'.join(current_content)+'\n')

def main(process,date):
    PRIORITY  = []
    OUTLAYER  = []
    INLAYER   = []
    KEY_TYPE  = []
    BOUNDARY  = []
    TEXT      = []
    LAYER_NO  = []
    RETICLE_ID =[]
    DA_TONE   = []
    SL_TONE   = []
    DICER     = []
    S8000     = []
    OVERTYPE  = []
    # CIS_BSI
    BPRIORITY = []
    BOUTLAYER = []
    BINLAYER  = []
    BKEY_TYPE = []
    BBOUNDARY = []
    BTEXT     = []
    # OVERLAY_BLOCK
    BASEPAD  = []
    DK_LAYER = []
    DK_LAYER_NO = []

    if os.path.isfile('./fab2/text/input_overlay.txt'):
        split_file()
    else:
        print("Please check thoe Input excel_overlay_sheet file.")

    OVERLAY_01 = ('./fab2/text/OVERLAY_01.txt')
    OVERLAYB_01 = ('./fab2/text/OVERLAYB_01.txt')
    if os.path.isfile(OVERLAY_01):
        with open('./fab2/text/OVERLAY_01.txt','r') as f:
            lines = f.readlines()
            for line in lines:
                line_st = line.strip()
                line_sp = line_st.split()
                if line_sp == []:
                    pass
                elif 'OVERLAY' in line:
                    PRIORITY.append(line_sp[0])
                    OUTLAYER.append(line_sp[1])
                    INLAYER.append(line_sp[2])
                    KEY_TYPE.append(line_sp[3])
                    TEXT.append(line_sp[5])
                    temp = []
                    temp.append(line_sp[4])
                    str_tmp = temp[0].split(',')
                    BOUNDARY.append(str_tmp)
                else:
                    pass
            f.close()
    if os.path.isfile(OVERLAYB_01):
        with open('./fab2/text/OVERLAYB_01.txt','r') as f:
            lines = f.readlines()
            for line in lines:
                line_st = line.strip()
                line_sp = line_st.split()
                if line_sp == []:
                    pass
                elif 'OVERLAYB' in line:
                    BPRIORITY.append(line_sp[0])
                    BOUTLAYER.append(line_sp[1])
                    BINLAYER.append(line_sp[2])
                    BKEY_TYPE.append(line_sp[3])
                    BTEXT.append(line_sp[5])
                    temp = []
                    temp.append(line_sp[4])
                    str_tmp = temp[0].split(',')
                    BBOUNDARY.append(str_tmp)
                else:
                    pass
            f.close()
    with open('./fab2/text/dicer.txt','r') as f:
        lines = f.readlines()
        for line in lines:
            line_st = line.strip()
            line_sp = line_st.split()
            if line_sp == []:
                pass
            elif line.startswith('OVERTYPE'):
                line_st = line.strip()
                line_sp = line_st.split()
                temp1=[]
                temp1.append(line_sp[1])
                OVERTYPE = temp1[0]
                continue
            else:
                LAYER_NO.append(line_sp[0])
                RETICLE_ID.append(line_sp[1])         
                DA_TONE.append(line_sp[2])
                SL_TONE.append(line_sp[3])
                DICER.append(line_sp[4])
                S8000.append(line_sp[5])
        f.close()
  
    for i in range(0,len(RETICLE_ID)):
        layer = RETICLE_ID[i]
        tone = DA_TONE[i]
        layer_no = LAYER_NO[i]
        if tone == "DK" :
            DK_LAYER.append(layer)
            DK_LAYER_NO.append(layer_no)
    
    if 'GN' in process:
        pad_temp = 'PG,'
    elif 'LD' in process:
        pad_temp = 'AA,A1'
    else:
        pad_temp = 'AA,'
    pad_temp1 = pad_temp.strip()
    BASEPAD = pad_temp1.split(',')
    key_name = process+'_PHOTOKEY_'+date
    path = ('./fab2/f2_gdsout/'+key_name)
    if os.path.isdir(path):
        pass
    else:
        os.makedirs('./fab2/f2_gdsout/'+key_name)
    path2 = ('./fab2/f2_gdsout/'+key_name+'/'+key_name+'/')
    if os.path.isdir(path2):
        pass
    else:
        os.makedirs('./fab2/f2_gdsout/'+key_name+'/'+key_name+'/')
    # BD18_S8000_external_file
    t_out= './fab2/f2_gdsout/'+key_name+'/'+key_name+'/'+key_name+'.txt'
    if os.path.exists(t_out):
        os.remove(t_out)
    else:
        with open(t_out, 'w') as f:
            pass

    # NORMAL_OVERLAY_Non_Blocking(need to BASEPAD)
    if (OVERTYPE == '100' or OVERTYPE == '200' or OVERTYPE == '7') and os.path.isfile(OVERLAY_01) == True:
        bllib = gdstk.Library()                    #BL_LIB
        brlib = gdstk.Library()                    #BR_LIB
        bl_top_cell = process + "_OVERLAY_BL_" + str(date)
        br_top_cell = process + "_OVERLAY_BR_" + str(date)
        bl_t = bllib.new_cell(bl_top_cell)         #BL_TOP_CELL
        br_t = brlib.new_cell(br_top_cell)         #BR_TOP_CELL

        data = {'priority':PRIORITY,'outlayer':OUTLAYER,'inlayer':INLAYER, 'key_type':KEY_TYPE,'boundary':BOUNDARY, 'text':TEXT}
        df = pd.DataFrame(data)
        df_sort = df.sort_values('priority')  #sort by priority  

        rect_y = 0
        y_max = 0   ## External_Y_Max 생성
        for i in range(0,len(df_sort)):
            PRIORITY = df_sort.iloc[i,0]
            OUTLAYER = df_sort.iloc[i,1]
            INLAYER  = df_sort.iloc[i,2]
            KEY_TYPE = df_sort.iloc[i,3]
            BOUNDARY = df_sort.iloc[i,4]
            TEXT     = df_sort.iloc[i,5]
            bl, br, = F2_OVERLAY_BL_BR_LETTER_r1_CIS.start(process,PRIORITY,OUTLAYER,INLAYER,KEY_TYPE,BOUNDARY,TEXT,bllib,brlib)
            bllib.add(bl)
            brlib.add(br)      
            txy = (TEXT.split('_')[0][0])
            if int(txy) == 7 :
                txt_y = 10
            else:
                txt_y = 12
            pro_now = PRIORITY
            over_y = int(KEY_TYPE.split('_')[9]) + txt_y
            bar_xy=(KEY_TYPE.split('_')[9])
            out_lay = (KEY_TYPE.split('_')[1])
            out_num = OUTLAYER
            out_typ = (KEY_TYPE.split('_')[2])
            in_lay = (KEY_TYPE.split('_')[5])

            if i == 0 :  
                pro_bak = pro_now
                bl_t.add(gdstk.Reference(bl,(0,0)))
                br_t.add(gdstk.Reference(br,(0,0)))
                blx_hot = (float(bar_xy)/2)                
                brx_hot = (float(bar_xy)/2)   # External_X_hotspot
                x_hot = (float(bar_xy)/2)   # External_X_hotspot
                y_hot = txt_y+float(bar_xy)/2 # External_Y_hotspot
                x_max = float(bar_xy)         # External_X_Max
                y_max = over_y                # External_Y_Max
                if BASEPAD != "":
                    for i in range(0,len(BASEPAD)):
                        no = BASEPAD[i]
                        if no == in_lay:
                            pass
                        elif no == out_lay:
                            if out_typ == "M":
                                bl_t.add(gdstk.rectangle((0,0),((float(bar_xy),(txt_y))), layer=int(out_num)))
                                br_t.add(gdstk.rectangle((0,0),((float(bar_xy),(txt_y))), layer=int(out_num)))            
                            else:
                                bl_t.add(gdstk.rectangle((0,0),((float(bar_xy),(txt_y))), layer=int(out_num)))
                                br_t.add(gdstk.rectangle((0,0),((float(bar_xy),(txt_y))), layer=int(out_num)))
                        else:
                            pass
            else:
                if pro_bak == pro_now:
                    rect_y = rect_y
                    y_max = y_max
                    if BASEPAD != "":
                        if any(no in RETICLE_ID for no in BASEPAD):
                            for i in range(0,len(LAYER_NO)):
                                layer = LAYER_NO[i]
                                name = RETICLE_ID[i]
                                for no in BASEPAD:
                                    if no == in_lay:
                                       pass
                                    elif no == out_lay:
                                        if out_typ == "M":
                                            bl_t.add(gdstk.rectangle((0,(y_max-over_y)),(float(bar_xy),y_max-(float(bar_xy))), layer=int(out_num)))
                                            br_t.add(gdstk.rectangle((0,(y_max-over_y)),(float(bar_xy),y_max-(float(bar_xy))), layer=int(out_num)))
                                        else:
                                            bl_t.add(gdstk.rectangle((0,(y_max-over_y)),(float(bar_xy),y_max-(float(bar_xy))), layer=int(out_num)))  
                                            br_t.add(gdstk.rectangle((0,(y_max-over_y)),(float(bar_xy),y_max-(float(bar_xy))), layer=int(out_num)))
                                    elif no == name:
                                        bl_t.add(gdstk.rectangle((0,(y_max-over_y)),(float(bar_xy),y_max-(float(bar_xy))), layer=int(layer)))
                                        br_t.add(gdstk.rectangle((0,(y_max-over_y)),(float(bar_xy),y_max-(float(bar_xy))), layer=int(layer)))
                                    else:
                                        pass    
                else :
                    pro_bak = pro_now
                    rect_y = rect_y + over_y
                    y_max = y_max + over_y
                    if BASEPAD != "":
                        if any(no in RETICLE_ID for no in BASEPAD):
                            for i in range(0,len(LAYER_NO)):
                                layer = LAYER_NO[i]
                                name = RETICLE_ID[i]
                                for no in BASEPAD:
                                    if no == in_lay:
                                       pass
                                    elif no == out_lay:
                                        if out_typ == "M":
                                            bl_t.add(gdstk.rectangle((0,(y_max-over_y)),(float(bar_xy),y_max-(float(bar_xy))), layer=int(out_num)))
                                            br_t.add(gdstk.rectangle((0,(y_max-over_y)),(float(bar_xy),y_max-(float(bar_xy))), layer=int(out_num)))
                                        else:
                                            bl_t.add(gdstk.rectangle((0,(y_max-over_y)),(float(bar_xy),y_max-(float(bar_xy))), layer=int(out_num)))  
                                            br_t.add(gdstk.rectangle((0,(y_max-over_y)),(float(bar_xy),y_max-(float(bar_xy))), layer=int(out_num)))
                                    elif no == name:
                                        bl_t.add(gdstk.rectangle((0,(y_max-over_y)),(float(bar_xy),y_max-(float(bar_xy))), layer=int(layer)))
                                        br_t.add(gdstk.rectangle((0,(y_max-over_y)),(float(bar_xy),y_max-(float(bar_xy))), layer=int(layer)))
                                    else:
                                        pass
                bl_t.add(gdstk.Reference(bl,(0,rect_y)))
                br_t.add(gdstk.Reference(br,(0,rect_y)))
        if "BD18" in process:
            bl_t.add(gdstk.rectangle((0,0),(float(bar_xy),y_max), layer=int(56)))
            br_t.add(gdstk.rectangle((0,0),(float(bar_xy),y_max), layer=int(56)))
        else:
            bl_t.add(gdstk.rectangle((0,0),(float(bar_xy),y_max), layer=int(63)))
            br_t.add(gdstk.rectangle((0,0),(float(bar_xy),y_max), layer=int(63)))                        
        output_name1 = './fab2/f2_gdsout/'+key_name+'/'+bl_top_cell+'.gds'
        output_name2 = './fab2/f2_gdsout/'+key_name+'/'+br_top_cell+'.gds'
        bllib.write_gds(output_name1)
        brlib.write_gds(output_name2)     
    elif OVERTYPE == '6' and os.path.isfile(OVERLAY_01) == True:
        ## OVERLAY_SPD
        lllib = gdstk.Library()                    #LL_LIB
        lrlib = gdstk.Library()                    #LR_LIB
        ullib = gdstk.Library()                    #UL_LIB
        urlib = gdstk.Library()                    #UR_LIB
        ll_top_cell = process + "_OVERLAY_LL_" + str(date)
        lr_top_cell = process + "_OVERLAY_LR_" + str(date)
        ul_top_cell = process + "_OVERLAY_UL_" + str(date)
        ur_top_cell = process + "_OVERLAY_UR_" + str(date)
        ll_t = lllib.new_cell(ll_top_cell)         #LL_TOP_CELL
        lr_t = lrlib.new_cell(lr_top_cell)         #LR_TOP_CELL
        ul_t = ullib.new_cell(ul_top_cell)         #UL_TOP_CELL
        ur_t = urlib.new_cell(ur_top_cell)         #UR_TOP_CELL
        
        data = {'priority':PRIORITY,'outlayer':OUTLAYER,'inlayer':INLAYER, 'key_type':KEY_TYPE,'boundary':BOUNDARY, 'text':TEXT}
        df = pd.DataFrame(data)
        df_sort = df.sort_values('priority')  #sort by priority  

        rect_y = 0
        y_max = 0   ## External_Y_Max 생성

        for i in range(0,len(df_sort)):
            PRIORITY = df_sort.iloc[i,0]
            OUTLAYER = df_sort.iloc[i,1]
            INLAYER  = df_sort.iloc[i,2]
            KEY_TYPE = df_sort.iloc[i,3]
            BOUNDARY = df_sort.iloc[i,4]
            TEXT     = df_sort.iloc[i,5]
            ll, lr, ul, ur = F2_OVERLAY_SiC_SPD_LL_LR_UL_UR_LETTER_r1.start(process,int(PRIORITY),int(OUTLAYER),int(INLAYER),KEY_TYPE,BOUNDARY,TEXT,lllib,lrlib,ullib,urlib)
            lllib.add(ll)
            lrlib.add(lr)
            ullib.add(ul)
            urlib.add(ur)
            txy = (TEXT.split('_')[0][0])
            if int(txy) == 7 :
                txt_y = 10
            else:
                txt_y = 12
            pro_now = int(PRIORITY)
            over_y = int(KEY_TYPE.split('_')[9]) + (txt_y*3)
            bar_xy=(KEY_TYPE.split('_')[9])
            if i == 0:  
                pro_bak = pro_now
                ll_t.add(gdstk.Reference(ll,(0,0)))
                lr_t.add(gdstk.Reference(lr,(0,0)))
                ul_t.add(gdstk.Reference(ul,(0,0)))
                ur_t.add(gdstk.Reference(ur,(0,0)))
                x_hot = float(bar_xy)/2           # External_X_hotspot
                y_hot = (txt_y*2)+float(bar_xy)/2 # External_Y_hotspot
                x_max = float(bar_xy)             # External_X_Max
                y_max = over_y                    # External_Y_Max
            else:
                if pro_bak == pro_now:
                    rect_y = rect_y
                    y_max = y_max
                else:
                    pro_bak = pro_now
                    rect_y = rect_y + over_y
                    y_max = y_max + over_y
                ll_t.add(gdstk.Reference(ll,(0,rect_y)))
                lr_t.add(gdstk.Reference(lr,(0,rect_y)))
                ul_t.add(gdstk.Reference(ul,(0,rect_y)))
                ur_t.add(gdstk.Reference(ur,(0,rect_y)))
        output_name1 = './fab2/f2_gdsout/'+key_name+'/'+ll_top_cell+'.gds'
        output_name2 = './fab2/f2_gdsout/'+key_name+'/'+lr_top_cell+'.gds'
        output_name3 = './fab2/f2_gdsout/'+key_name+'/'+ul_top_cell+'.gds'
        output_name4 = './fab2/f2_gdsout/'+key_name+'/'+ur_top_cell+'.gds'
        lllib.write_gds(output_name1)
        lrlib.write_gds(output_name2)
        ullib.write_gds(output_name3)
        urlib.write_gds(output_name4)  
    elif (OVERTYPE == '3' or OVERTYPE == '4') and os.path.isfile(OVERLAY_01) == True:
        ## OVERLAY_SPD
        lllib = gdstk.Library()                    #LL_LIB
        lrlib = gdstk.Library()                    #LR_LIB
        ullib = gdstk.Library()                    #UL_LIB
        urlib = gdstk.Library()                    #UR_LIB
        ll_top_cell = process + "_OVERLAY_LL_" + str(date)
        lr_top_cell = process + "_OVERLAY_LR_" + str(date)
        ul_top_cell = process + "_OVERLAY_UL_" + str(date)
        ur_top_cell = process + "_OVERLAY_UR_" + str(date)
        ll_t = lllib.new_cell(ll_top_cell)         #LL_TOP_CELL
        lr_t = lrlib.new_cell(lr_top_cell)         #LR_TOP_CELL
        ul_t = ullib.new_cell(ul_top_cell)         #UL_TOP_CELL
        ur_t = urlib.new_cell(ur_top_cell)         #UR_TOP_CELL
        
        data = {'priority':PRIORITY,'outlayer':OUTLAYER,'inlayer':INLAYER, 'key_type':KEY_TYPE,'boundary':BOUNDARY, 'text':TEXT}
        df = pd.DataFrame(data)
        df_sort = df.sort_values('priority')  #sort by priority  

        rect_y = 0
        y_max = 0   ## External_Y_Max 생성

        for i in range(0,len(df_sort)):
            PRIORITY = df_sort.iloc[i,0]
            OUTLAYER = df_sort.iloc[i,1]
            INLAYER  = df_sort.iloc[i,2]
            KEY_TYPE = df_sort.iloc[i,3]
            BOUNDARY = df_sort.iloc[i,4]
            TEXT     = df_sort.iloc[i,5]
            ll, lr, ul, ur = F2_OVERLAY_SPD_LL_LR_UL_UR_LETTER_r1.start(process,int(PRIORITY),int(OUTLAYER),int(INLAYER),KEY_TYPE,BOUNDARY,TEXT,lllib,lrlib,ullib,urlib)
            lllib.add(ll)
            lrlib.add(lr)
            ullib.add(ul)
            urlib.add(ur)
            txy = (TEXT.split('_')[0][0])
            if int(txy) == 7:
                txt_y = 10
            else:
                txt_y = 12
            pro_now = int(PRIORITY)
            over_y = int(KEY_TYPE.split('_')[9]) + txt_y
            bar_xy=(KEY_TYPE.split('_')[9])
            if i == 0:  
                pro_bak = pro_now
                ll_t.add(gdstk.Reference(ll,(0,0)))
                lr_t.add(gdstk.Reference(lr,(0,0)))
                ul_t.add(gdstk.Reference(ul,(0,0)))
                ur_t.add(gdstk.Reference(ur,(0,0)))
                x_hot = float(bar_xy)/2       # External_X_hotspot
                y_hot = txt_y+float(bar_xy)/2 # External_Y_hotspot
                x_max = float(bar_xy)+txt_y   # External_X_Max
                y_max = over_y                # External_Y_Max
            else:
                if pro_bak == pro_now:
                    rect_y = rect_y
                    y_max = y_max
                else :
                    pro_bak = pro_now
                    rect_y = rect_y + over_y
                    y_max = y_max + over_y
                ll_t.add(gdstk.Reference(ll,(0,rect_y)))
                lr_t.add(gdstk.Reference(lr,(0,rect_y)))
                ul_t.add(gdstk.Reference(ul,(0,rect_y)))
                ur_t.add(gdstk.Reference(ur,(0,rect_y)))
        output_name1 = './fab2/f2_gdsout/'+key_name+'/'+ll_top_cell+'.gds'
        output_name2 = './fab2/f2_gdsout/'+key_name+'/'+lr_top_cell+'.gds'
        output_name3 = './fab2/f2_gdsout/'+key_name+'/'+ul_top_cell+'.gds'
        output_name4 = './fab2/f2_gdsout/'+key_name+'/'+ur_top_cell+'.gds'
        lllib.write_gds(output_name1)
        lrlib.write_gds(output_name2)
        ullib.write_gds(output_name3)
        urlib.write_gds(output_name4)
    # OVERLAY_NORMAL/SPD_external_file
    pro = process.split('_')[0]
    gds_over = glob.glob('./fab2/f2_gdsout/'+key_name+'/'+'*_OVERLAY*.gds')
    for i in range(0,len(gds_over)) :
        top1 = gds_over[i].split('.gds')[0]
        top = os.path.basename(top1)
        ovlist = top.split('_')

        for i in range(0,len(ovlist)):
            if "OVERLAY" in ovlist[i]:
                over = ovlist[i]
                overty=ovlist[i+1]
        out = './fab2/f2_gdsout/'+key_name+'/'+key_name+'/'+top+"."+over+'_'+overty
        with open (out,"w")as f:
            f.write("File_Type\t\t\t \"GDS\"\n")
            f.write("Hotspot_Name\t\t\t \"1\"\n")
            if overty == 'BL':
                f.write("Hotspot_X\t\t\t \"%s\"\n" %(blx_hot))
            elif overty == 'BR':
                f.write("Hotspot_X\t\t\t \"%s\"\n" %(brx_hot))
            else:
                f.write("Hotspot_X\t\t\t \"%s\"\n" %(x_hot))
            f.write("Hotspot_Y\t\t\t \"%s\"\n" %(y_hot)) 
            f.write("Hotspot_End\n")
            f.write("Version\t\t\t\t 9\n")
            f.write("File\t\t\t\t \"$STD_KEY/%s/%s/%s.gds\"\n" %(pro,key_name,top))
            f.write("Topstr\t\t\t\t \"%s\"\n" %(top))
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
            f.close()
        with open (t_out,"a")as f:
            if overty == 'BL':
                f.write("%s.gds\t%s\t%s\t0\t0\t%s\t%s\t%s\t%s\n" %(top,over+'_'+overty,top,x_max,y_max,blx_hot,y_hot))
            elif overty == 'BR':
                f.write("%s.gds\t%s\t%s\t0\t0\t%s\t%s\t%s\t%s\n" %(top,over+'_'+overty,top,x_max,y_max,brx_hot,y_hot))
            else:
                f.write("%s.gds\t%s\t%s\t0\t0\t%s\t%s\t%s\t%s\n" %(top,over+'_'+overty,top,x_max,y_max,x_hot,y_hot))
    if OVERTYPE == 7 and os.path.isfile(OVERLAYB_01) == True:
    ## OVERLAY_BSI
        blblib = gdstk.Library()                    #BSI_BL_LIB
        brblib = gdstk.Library()                    #BSI_BR_LIB
        blb_top_cell = process + "_OVERLAYB_BL_" + str(date)
        brb_top_cell = process + "_OVERLAYB_BR_" + str(date)
        blb_t = blblib.new_cell(blb_top_cell)         #BSI_BL_TOP_CELL
        brb_t = brblib.new_cell(brb_top_cell)         #BSI_BR_TOP_CELL

        data = {'priority':BPRIORITY,'outlayer':BOUTLAYER,'inlayer':BINLAYER,'key_type':BKEY_TYPE,'boundary':BBOUNDARY,'text':BTEXT}
        df = pd.DataFrame(data)
        df_sort = df.sort_values('priority')  #sort by priority  

        rect_y = 0
        y_max = 0   ## External_Y_Max 생성
        for i in range(0,len(df_sort)):
            BPRIORITY = df_sort.iloc[i,0]
            BOUTLAYER = df_sort.iloc[i,1]
            BINLAYER  = df_sort.iloc[i,2]
            BKEY_TYPE = df_sort.iloc[i,3]
            BBOUNDARY = df_sort.iloc[i,4]
            BTEXT     = df_sort.iloc[i,5]
            blb, brb, = F2_OVERLAYB_BL_BR_LETTER_r1.start(int(BPRIORITY),int(BOUTLAYER),int(BINLAYER),BKEY_TYPE,BBOUNDARY,BTEXT,blblib,brblib)
            blblib.add(blb)
            brblib.add(brb)

            txy = (TEXT.split('_')[0][0])
            if int(txy) == 7:
                txt_y = 10
            else:
                txt_y = 12
            pro_now = int(BPRIORITY)
            over_y = int(BKEY_TYPE.split('_')[9])+txt_y
            bar_xy=(BKEY_TYPE.split('_')[9])

            ## 첫번째 셀 배치 시작 (0,0)
            if i == 0 :  
                pro_bak = pro_now
                blb_t.add(gdstk.Reference(blb,(float(bar_xy),0)))
                brb_t.add(gdstk.Reference(brb,(0,0)))
                blx_hot = float(bar_xy)+(float(bar_xy)/2)     # External_bl_X_hotspot
                brx_hot = (float(bar_xy)/2)                   # External_br_X_hotspot
                y_hot = txt_y+float(bar_xy)/2  # External_Y_hotspot
                xb_max = float(bar_xy)*2       # External_X_Max
                yb_max = over_y  
            else:
                if pro_bak == pro_now:
                    rect_y = rect_y
                    yb_max = yb_max
                else :
                    pro_bak = pro_now
                    rect_y = rect_y + over_y
                    yb_max = yb_max + over_y
                blb_t.add(gdstk.Reference(blb,(0,rect_y)))
                brb_t.add(gdstk.Reference(brb,(0,rect_y)))
    elif (OVERTYPE == 1 or OVERTYPE == 2) and os.path.isfile(OVERLAYB_01) == True:
    ## OVERLAY_BSI
        blblib = gdstk.Library()                    #BSI_BL_LIB
        brblib = gdstk.Library()                    #BSI_BR_LIB
        blb_top_cell = process + "_OVERLAYB_BL_" + str(date)
        brb_top_cell = process + "_OVERLAYB_BR_" + str(date)
        blb_t = blblib.new_cell(blb_top_cell)         #BSI_BL_TOP_CELL
        brb_t = brblib.new_cell(brb_top_cell)         #BSI_BR_TOP_CELL

        data = {'priority':BPRIORITY,'outlayer':BOUTLAYER,'inlayer':BINLAYER,'key_type':BKEY_TYPE,'boundary':BBOUNDARY,'text':BTEXT}
        df = pd.DataFrame(data)
        df_sort = df.sort_values('priority')  #sort by priority  

        rect_y = 0
        y_max = 0   ## External_Y_Max 생성
        for i in range(0,len(df_sort)):
            BPRIORITY = df_sort.iloc[i,0]
            BOUTLAYER = df_sort.iloc[i,1]
            BINLAYER  = df_sort.iloc[i,2]
            BKEY_TYPE = df_sort.iloc[i,3]
            BBOUNDARY = df_sort.iloc[i,4]
            BTEXT     = df_sort.iloc[i,5]
            blb, brb, = F2_OVERLAYB_BL_BR_LETTER_r1.start(int(BPRIORITY),int(BOUTLAYER),int(BINLAYER),BKEY_TYPE,BBOUNDARY,BTEXT,blblib,brblib)
            blblib.add(blb)
            brblib.add(brb)

            txy = (TEXT.split('_')[0][0])
            if int(txy) == 7:
                txt_y = 10
            else:
                txt_y = 12
            pro_now = int(BPRIORITY)
            over_y = int(BKEY_TYPE.split('_')[9])+txt_y
            bar_xy=(BKEY_TYPE.split('_')[9])
            
            ## 첫번째 셀 배치 시작 (0,0)
            if i == 0:
                pro_bak = pro_now
                blb_t.add(gdstk.Reference(blb,(float(bar_xy),0)))
                brb_t.add(gdstk.Reference(brb,(0,0)))
                blx_hot = float(bar_xy)+(float(bar_xy)/2)     # External_bl_X_hotspot
                brx_hot = (float(bar_xy)/2)                   # External_br_X_hotspot
                y_hot = txt_y+float(bar_xy)/2  # External_Y_hotspot
                xb_max = float(bar_xy)*2       # External_X_Max
                yb_max = over_y                # External_Y_Max
            else:
                if pro_bak == pro_now:
                    rect_y = rect_y
                    yb_max = yb_max
                else:
                    pro_bak = pro_now
                    rect_y = rect_y + over_y
                    yb_max = yb_max + over_y                   
                blb_t.add(gdstk.Reference(blb,(0,rect_y)))
                brb_t.add(gdstk.Reference(brb,(0,rect_y)))               
        # Add Block_boundary
        if "BD18" in process:
            blb_t.add(gdstk.rectangle((0,0),(float(bar_xy),yb_max), layer=int(56)))
            brb_t.add(gdstk.rectangle((float(bar_xy),0),((float(bar_xy)*2),yb_max), layer=int(56)))
        else:
            blb_t.add(gdstk.rectangle((0,0),(float(bar_xy),yb_max), layer=int(63)))
            brb_t.add(gdstk.rectangle((float(bar_xy),0),((float(bar_xy)*2),yb_max), layer=int(63)))                      
        output_name1 = './fab2/f2_gdsout/'+key_name+'/'+blb_top_cell+".gds"
        output_name2 = './fab2/f2_gdsout/'+key_name+'/'+brb_top_cell+".gds"
        blblib.write_gds(output_name1)
        brblib.write_gds(output_name2)
    # OVERLAY_BSI_external_file 
    pro = process.split('_')[0]
    gds_over = glob.glob('./fab2/f2_gdsout/'+key_name+'/'+'*_OVERLAYB_*.gds')
    for i in range(0,len(gds_over)) :
        top1 =gds_over[i].split('.gds')[0]
        top = os.path.basename(top1)
        ovlist = top.split('_')

        for i in range(0,len(ovlist)):
            if "OVERLAYB" in ovlist[i]:
                over = ovlist[i]
                overty=ovlist[i+1]
        out = './fab2/f2_gdsout/'+key_name+'/'+key_name+'/'+top+ "."+over+'_'+overty
        with open (out,"w")as f:
            f.write("File_Type\t\t\t \"GDS\"\n")
            f.write("Hotspot_Name\t\t\t \"1\"\n")
            if overty == 'BL':
                f.write("Hotspot_X\t\t\t \"%s\"\n" %(blx_hot))
            elif  overty == 'BR':
                f.write("Hotspot_X\t\t\t \"%s\"\n" %(brx_hot))
            f.write("Hotspot_Y\t\t\t \"%s\"\n" %(y_hot)) 
            f.write("Hotspot_End\n")
            f.write("Version\t\t\t\t 9\n")
            f.write("File\t\t\t\t \"$STD_KEY/%s/%s/%s.gds\"\n" %(pro,key_name,top))
            f.write("Topstr\t\t\t\t \"%s\"\n" %(top))
            f.write("BlTopStr\t\t\t \"NONE\"\n")
            f.write("SizeLay\t\t\t\t -1\n")
            f.write("SizeDT\t\t\t\t -1\n")
            f.write("Strip\t\t\t\t 0\n")
            f.write("Missing_OK\t\t\t 0\n")
            f.write("Snap_OK\t\t\t\t 0\n")
            f.write("Inhibit_Autosize\t\t 0\n")
            f.write("X_Min\t\t\t\t \"0\"\n")
            f.write("Y_Min\t\t\t\t \"0\"\n")
            f.write("X_Max\t\t\t\t \"%s\"\n" %(xb_max))
            f.write("Y_Max\t\t\t\t \"%s\"\n" %(yb_max))
            f.write("SB_Ext\t\t\t\t 0\n")
            f.write("SB_File_Loc\t\t\t \"NONE\"\n")
            f.write("SB_Min_X\t\t\t 0\n")
            f.write("SB_Min_Y\t\t\t 0\n")
            f.write("SB_Max_X\t\t\t 0\n")
            f.write("SB_Max_Y\t\t\t 0\n")
            f.write("SB_Align\t\t\t \"CC\"\n")
            f.write("Comment\t\t\t\t 0\n")
            f.write("End_Processes\n")
            f.close()
        with open (t_out,"a")as f:
            if overty == 'BL':
                f.write("%s.gds\t%s\t%s\t0\t0\t%s\t%s\t%s\t%s\n" %(top,over+'_'+overty,top,xb_max,yb_max,blx_hot,y_hot))
            elif overty == 'BR':
                f.write("%s.gds\t%s\t%s\t0\t0\t%s\t%s\t%s\t%s\n" %(top,over+'_'+overty,top,xb_max,yb_max,brx_hot,y_hot))

    ## ETC_KEY_Drawing
    PRIORITY = []
    OUTLAYER = []
    INLAYER  = []
    KEY_TYPE = []
    BOUNDARY = []
    TEXT     = []
    LAYER_NO = []
    RETICLE_ID=[]
    DA_TONE  = []
    SL_TONE  = []
    DICER    = []
    S8000    = []

    file_list = [f'./fab2/text/WOVERLAY_0{i}.txt' for i in range(1,7)]
    for file in file_list:
        file_st=str(file).strip()
        file_sp = os.path.basename(file_st)
        file_n=file_sp.split('.')[0]
        inboxlib = gdstk.Library()
        outboxlib = gdstk.Library()
        in_top_cell = process +"_"+ file_n + "_INNER_" + str(date)
        out_top_cell = process +"_"+ file_n + "_OUTER_" + str(date)
        in_top = inboxlib.new_cell(in_top_cell)
        out_top = outboxlib.new_cell(out_top_cell) 

        with open(file,'r') as f:

            PRIORITY = []
            OUTLAYER = []
            INLAYER  = []
            KEY_TYPE = []
            TEXT     = []
            BOUNDARY = []

            lines = f.readlines()
            for line in lines:
                line_st=line.strip()
                line_sp=line_st.split()
                PRIORITY.append(line_sp[0])
                OUTLAYER.append(line_sp[1])
                INLAYER.append(line_sp[2])
                KEY_TYPE.append(line_sp[3])
                TEXT.append(line_sp[5])
                temp = []
                temp.append(line_sp[4])
                str_tmp = temp[0].split(',')
                BOUNDARY.append(str_tmp)

        data = {'priority':PRIORITY,'outlayer':OUTLAYER,'inlayer':INLAYER, 'key_type':KEY_TYPE,'boundary':BOUNDARY, 'text':TEXT}
        df = pd.DataFrame(data)
        df_sort = df.sort_values('priority')  #sort by priority  

        cnt = 0
        box_width = 32
        box_height = 42
        # pro_now 값에 따른 고정 위치 맵 생성 (1~8)
        pos_map = {
            1:(0,0),
            2:(0,box_height*1),
            3:(0,box_height*2),
            4:(0,box_height*3),
            5:(box_width*1,0),
            6:(box_width*1,box_height*1),
            7:(box_width*1,box_height*2),
            8:(box_width*1,box_height*3),
        }
        x_max = box_width*2
        y_max = box_height*4
        for i in range(0,len(df_sort)):
            PRIORITY = df_sort.iloc[i,0]
            OUTLAYER = df_sort.iloc[i,1]
            INLAYER  = df_sort.iloc[i,2]
            KEY_TYPE = df_sort.iloc[i,3]
            BOUNDARY = df_sort.iloc[i,4]
            TEXT     = df_sort.iloc[i,5]
            inbox, outbox, = F2_OVERLAY_W_STITCHING_r0.start(int(PRIORITY),int(OUTLAYER),int(INLAYER),KEY_TYPE,BOUNDARY,TEXT,inboxlib,outboxlib,cnt)
            cnt += 1
            inboxlib.add(inbox)
            outboxlib.add(outbox) 
            txy = (TEXT.split('_')[0][0])
            if int(txy) == 7 :
                txt_y = 10
            else:
                txt_y = 12
            over_y = int(KEY_TYPE.split('_')[9]) + txt_y
            bar_xy=int(KEY_TYPE.split('_')[9])
            pro_now = int(PRIORITY)
            if pro_now in pos_map:
                x_pos, y_pos = pos_map[pro_now]
            else:
                x_pos, y_pos = (0,0)
            in_top.add(gdstk.Reference(inbox,(x_pos,y_pos)))
            out_top.add(gdstk.Reference(outbox,(x_pos,y_pos)))
            for pos in pos_map.values():
                x_pos, y_pos = pos
                rect_w = box_width
                rect_h = box_height
                in_top.add(gdstk.rectangle((x_pos,y_pos),(x_pos+rect_w,y_pos+rect_h),layer=63))
                out_top.add(gdstk.rectangle((x_pos,y_pos),(x_pos+rect_w,y_pos+rect_h),layer=63))          
        output_name1 = './fab2/f2_gdsout/'+key_name+'/'+in_top_cell+'.gds'
        output_name2 = './fab2/f2_gdsout/'+key_name+'/'+out_top_cell+'.gds'
        inboxlib.write_gds(output_name1)
        outboxlib.write_gds(output_name2)
    else:
        pass
    # OVERLAY_NORMAL/SPD_external_file
    pro = process.split('_')[0]
    gds_over = glob.glob('./fab2/f2_gdsout/'+key_name+'/'+'*_WOVERLAY*.gds')
    for i in range(0,len(gds_over)) :
        top1 = gds_over[i].split('.gds')[0]
        top = os.path.basename(top1)
        ovlist = top.split('_')

        for i in range(0,len(ovlist)):
            if "WOVERLAY" in ovlist[i]:
                over = ovlist[i]
                overty=ovlist[i+1]
                boxty=ovlist[i+2]
        out = './fab2/f2_gdsout/'+key_name+'/'+key_name+'/'+top+"."+over+'_'+overty+'_'+boxty
        with open (out,"w")as f:
            f.write("File_Type\t\t\t \"GDS\"\n")
            f.write("Hotspot_Name\t\t\t \"1\"\n")
            f.write("Hotspot_X\t\t\t \"0\"\n")
            f.write("Hotspot_Y\t\t\t \"0\"\n") 
            f.write("Hotspot_End\n")
            f.write("Version\t\t\t\t 9\n")
            f.write("File\t\t\t\t \"$STD_KEY/%s/%s/%s.gds\"\n" %(pro,key_name,top))
            f.write("Topstr\t\t\t\t \"%s\"\n" %(top))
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
            f.close()
        with open (t_out,"a")as f:
                f.write("%s.gds\t%s\t%s\t0\t0\t%s\t%s\t%s\t%s\n" %(top,over+'_'+overty+'_'+boxty,top,x_max,y_max,'0','0'))
    if os.path.isfile('./fab2/text/dicer.txt'):
        with open('./fab2/text/dicer.txt','r') as f:
            lines = f.readlines()
            for line in lines:
                line_st=line.strip()
                line_sp=line_st.split()
                if line_sp == []:
                    pass
                elif line.startswith('OVERTYPE'):
                    continue          
                else:
                    line_st=line.strip()
                    line_sp=line_st.split()
                    LAYER_NO.append(line_sp[0])
                    RETICLE_ID.append(line_sp[1])         
                    DA_TONE.append(line_sp[2])
                    SL_TONE.append(line_sp[3])
                    DICER.append(line_sp[4])
                    S8000.append(line_sp[5])
            f.close()
    else:
        pass
    # Layers_file_make
    if os.path.isfile('./fab2/text/dicer.txt'):  
        out = './fab2/f2_gdsout/'+key_name+'/'+key_name+'/'+key_name+".layers"
        with open (out,"w")as f:    
            pre_layer = []
            f.write("Version\t\t\t\t\t 6\n")
            for i in range(0,len(LAYER_NO)):
                layer = LAYER_NO[i]
                name = RETICLE_ID[i]
                if layer in pre_layer:
                    continue
                else:                     
                    if DA_TONE[i] == "DK":
                        filed_tone = "Clear"
                    elif DA_TONE[i] == "CL":
                        filed_tone = "Dark"
                    if SL_TONE[i] == "DK":
                        sl_tone = "Dark"
                    elif SL_TONE[i] == "CL":
                        sl_tone = "Clear"  
                    elif SL_TONE[i] == "ACL":
                        sl_tone = "Clear"    
                    pre_layer.append(layer)                         
                    f.write("Layer\t\t\t\t\t %s\n"%(layer))
                    f.write("Layer_Datatype\t\t\t\t 0\n")
                    f.write("Field_Polarity\t\t\t\t \"%s\"\n" %(filed_tone))
                    f.write("Scribe_Polarity\t\t\t\t \"%s\"\n" %(sl_tone)) 
                    f.write("Drop\t\t\t\t\t \"\"\n")
                    f.write("Comment\t\t\t\t\t \"%s\"\n" %(name)) 
                    f.write("Groups\t\t\t\t\t \"\"\n")
                    f.write("\n")
            if "IL" in process or "IB" in process :
                f.write("Layer\t\t\t\t\t 98\n")
                f.write("Layer_Datatype\t\t\t\t 0\n")
                f.write("Field_Polarity\t\t\t\t \"Dark\"\n")
                f.write("Scribe_Polarity\t\t\t\t \"Dark\"\n") 
                f.write("Drop\t\t\t\t\t \"\"\n")
                f.write("Comment\t\t\t\t\t \"PSM\"\n") 
                f.write("Groups\t\t\t\t\t \"\"\n")
                f.write("\n")
                f.write("Layer\t\t\t\t\t 98\n")
                f.write("Layer_Datatype\t\t\t\t 1\n")
                f.write("Field_Polarity\t\t\t\t \"Dark\"\n")
                f.write("Scribe_Polarity\t\t\t\t \"Dark\"\n") 
                f.write("Drop\t\t\t\t\t \"\"\n")
                f.write("Comment\t\t\t\t\t \"PSM\"\n") 
                f.write("Groups\t\t\t\t\t \"\"\n")
                f.write("\n")
                f.write("Layer\t\t\t\t\t 100\n")
                f.write("Layer_Datatype\t\t\t\t 0\n")
                f.write("Field_Polarity\t\t\t\t \"Dark\"\n")
                f.write("Scribe_Polarity\t\t\t\t \"Dark\"\n") 
                f.write("Drop\t\t\t\t\t \"\"\n")
                f.write("Comment\t\t\t\t\t \"FR_BOUNDARY\"\n") 
                f.write("Groups\t\t\t\t\t \"\"\n")
                f.write("\n")
                f.write("End_of_Layers\n")
                f.write("\n")
                f.write("Layer\t\t\t\t\t \"98\"\n")
                f.write("Layer_Datatype\t\t\t\t \"0\"\n")
                f.write("Comment\t\t\t\t\t \"*\"\n") 
                f.write("Field_Polarity\t\t\t\t \"Dark\"\n")
                f.write("Scribe_Polarity\t\t\t\t \"Dark\"\n") 
                f.write("Inv\t\t\t\t\t 0\n")
                f.write("Item\t\t\t\t\t \"CDBAR,TP,OPCTP,SEMBAR\"\n") 
                f.write("Any\t\t\t\t\t 0\n")
                f.write("Restrict\t\t\t\t \"DevType\"\n") 
                f.write("What\t\t\t\t\t \"Shape\"\n") 
                f.write("Operation\t\t\t\t \"GENSHAPE\"\n") 
                f.write("Version_Num\t\t\t\t 8\n")
                f.write("Gen_Region\t\t\t\t 0\n")
                f.write("Do_Regular_Regions\t\t\t 0\n")
                f.write("Do_Computed_Regions\t\t\t 0\n")
                f.write("Is_Ring\t\t\t\t\t 0\n")
                f.write("External\t\t\t\t 0\n")
                f.write("Size_LEFT\t\t\t\t \"\"\n")
                f.write("Size_RIGHT\t\t\t\t \"\"\n")
                f.write("Size_BOTTOM\t\t\t\t \"\"\n")
                f.write("Size_TOP\t\t\t\t \"\"\n")
                f.write("ResHole\t\t\t\t\t 0\n")
                f.write("Trim_To_Field\t\t\t\t 0\n")
                f.write("Apply_to_Descs\t\t\t\t 0\n")
                f.write("Drop\t\t\t\t\t \"\"\n")
                f.write("Comments\t\t\t\t 0\n")
                f.write("\n")
                f.write("Layer\t\t\t\t\t \"98\"\n")
                f.write("Layer_Datatype\t\t\t\t \"1\"\n")
                f.write("Comment\t\t\t\t\t \"*\"\n") 
                f.write("Field_Polarity\t\t\t\t \"Dark\"\n")
                f.write("Scribe_Polarity\t\t\t\t \"Dark\"\n") 
                f.write("Inv\t\t\t\t\t 0\n")
                f.write("Item\t\t\t\t\t \"CHIP\"\n")
                f.write("Any\t\t\t\t\t 0\n")
                f.write("Restrict\t\t\t\t \"DevType\"\n") 
                f.write("What\t\t\t\t\t \"Shape\"\n") 
                f.write("Operation\t\t\t\t \"GENSHAPE\"\n") 
                f.write("Version_Num\t\t\t\t 8\n")
                f.write("Gen_Region\t\t\t\t 0\n")
                f.write("Do_Regular_Regions\t\t\t 0\n")
                f.write("Do_Computed_Regions\t\t\t 0\n")
                f.write("Is_Ring\t\t\t\t\t 0\n")
                f.write("External\t\t\t\t 0\n")
                f.write("Size_LEFT\t\t\t\t \"\"\n")
                f.write("Size_RIGHT\t\t\t\t \"\"\n")
                f.write("Size_BOTTOM\t\t\t\t \"\"\n")
                f.write("Size_TOP\t\t\t\t \"\"\n")
                f.write("ResHole\t\t\t\t\t 0\n")
                f.write("Trim_To_Field\t\t\t\t 0\n")
                f.write("Apply_to_Descs\t\t\t\t 0\n")
                f.write("Drop\t\t\t\t\t \"\"\n")
                f.write("Comments\t\t\t\t 0\n")
                f.write("\n")
                f.write("Layer\t\t\t\t\t \"100\"\n")
                f.write("Layer_Datatype\t\t\t\t \"0\"\n")
                f.write("Comment\t\t\t\t\t \"*\"\n") 
                f.write("Field_Polarity\t\t\t\t \"Dark\"\n")
                f.write("Scribe_Polarity\t\t\t\t \"Dark\"\n") 
                f.write("Inv\t\t\t\t\t 0\n")
                f.write("Item\t\t\t\t\t \"FRAME\"\n") 
                f.write("Any\t\t\t\t\t 0\n")
                f.write("Restrict\t\t\t\t \"OldStyle\"\n") 
                f.write("What\t\t\t\t\t \"Outline\"\n") 
                f.write("Operation\t\t\t\t \"GENSHAPE\"\n") 
                f.write("Version_Num\t\t\t\t 8\n")
                f.write("Gen_Region\t\t\t\t 0\n")
                f.write("Do_Regular_Regions\t\t\t 0\n")
                f.write("Do_Computed_Regions\t\t\t 0\n")
                f.write("Is_Ring\t\t\t\t\t 0\n")
                f.write("External\t\t\t\t 0\n")
                f.write("Size_LEFT\t\t\t\t \"\"\n")
                f.write("Size_RIGHT\t\t\t\t \"\"\n")
                f.write("Size_BOTTOM\t\t\t\t \"\"\n")
                f.write("Size_TOP\t\t\t\t \"\"\n")
                f.write("ResHole\t\t\t\t\t 0\n")
                f.write("Trim_To_Field\t\t\t\t 0\n")
                f.write("Apply_to_Descs\t\t\t\t 0\n")
                f.write("Drop\t\t\t\t\t \"\"\n")
                f.write("Comments\t\t\t\t 0\n")
                f.write("\n")
                f.write("End_of_Operations\n")
                f.close()
            else:
                pass

    # CIS_SF120
    if ('IL' in process or 'IB' in process) and '80UM' in process:
        slib = gdstk.Library() # lib 생성
        scell_name = process +"_SF120_"+ date
        scell = slib.new_cell(scell_name) # cell 생성
        scheck = 0
        pre = gdstk.Cell("pre")
        for i in range(0,len(LAYER_NO)) :
            layer_no = LAYER_NO[i]
            tone = DA_TONE[i]
            if layer_no == "21":
                x1 = 5
                y1 = 25.5
                for i in range(5):
                    type1 = gdstk.rectangle((x1,y1),(x1+18,y1+1), layer=int(layer_no))
                    scell.add(type1)
                    y1 += 2
                x2 = 25.5
                y2 = 37
                for i in range(5):
                    type2 = gdstk.rectangle((x2,y2),(x2+1,y2+18), layer=int(layer_no))
                    scell.add(type2)
                    x2 += 2
                scheck = scheck + 1
            elif layer_no == '28' or S8000[i] == "0" and tone =='CL' :
                x1 = 65
                y1 = 26.75
                for i in range(7):
                    type1 = gdstk.rectangle((x1,y1),(x1+18,y1+0.5), layer=int(layer_no))
                    scell.add(type1)
                    y1 += 1
                x2 = 86.75
                y2 = 37
                for i in range(7):
                    type2 = gdstk.rectangle((x2,y2),(x2+0.5,y2+18), layer=int(layer_no))
                    scell.add(type2)
                    x2 += 1
                x3 = 125
                y3 = 26.6
                for i in range(9):
                    type3 = gdstk.rectangle((x3,y3),(x3+18,y3+0.4), layer=int(layer_no))
                    scell.add(type3)
                    y3 += 0.8
                x4 = 146.6
                y4 = 37
                for i in range(9):
                    type4 = gdstk.rectangle((x4,y4),(x4+0.4,y4+18), layer=int(layer_no))
                    scell.add(type4)
                    x4 += 0.8
                scheck = scheck + 1 
            elif S8000[i] == "0" and tone =='DK' :
                x1 = 65
                y1 = 26.75
                for i in range(7):
                    type1 = gdstk.rectangle((x1,y1),(x1+18,y1+0.5), layer=int(layer_no))
                    pre.add(type1)
                    y1 += 1
                x2 = 86.75
                y2 = 37
                for i in range(7):
                    type2 = gdstk.rectangle((x2,y2),(x2+0.5,y2+18), layer=int(layer_no))
                    pre.add(type2)
                    x2 += 1
                rect = gdstk.rectangle((60,0),(120,60))
                type3_f = gdstk.boolean(rect,gdstk.Reference(pre),"not",layer=int(layer_no))
                scell.add(*type3_f)
                x3 = 125
                y3 = 26.6
                for i in range(9):
                    type4 = gdstk.rectangle((x3,y3),(x3+18,y3+0.4), layer=int(layer_no))
                    pre.add(type4)
                    y3 += 0.8
                x4 = 146.6
                y4 = 37
                for i in range(9):
                    type5 = gdstk.rectangle((x4,y4),(x4+0.4,y4+18), layer=int(layer_no))
                    pre.add(type5)
                    x4 += 0.8
                rect = gdstk.rectangle((120,0),(180,60))
                type6_f = gdstk.boolean(rect,gdstk.Reference(pre),"not",layer=int(layer_no))
                scell.add(*type6_f)
                scheck = scheck + 1  
            elif S8000[i] == "-" :
                pass
        #print(scheck)
        if scheck != 0: 
            bound1 = gdstk.rectangle((0,0),(60,60), layer=int(63))
            bound2 = gdstk.rectangle((0,0),(60,60), layer=int(3))
            bound3 = gdstk.rectangle((60,0),(120,60), layer=int(63))
            bound4 = gdstk.rectangle((60,0),(120,60), layer=int(3))
            bound5 = gdstk.rectangle((120,0),(180,60), layer=int(63))
            bound6 = gdstk.rectangle((120,0),(180,60), layer=int(3))
            scell.add(bound1)
            scell.add(bound2) 
            scell.add(bound3) 
            scell.add(bound4) 
            scell.add(bound5)
            scell.add(bound6) 
            x1_max = 180
            y1_max = 60
            output_name ='./fab2/f2_gdsout/'+key_name+'/'+scell_name+".gds"
            slib.write_gds(output_name)
            # SF120_external_file
            gds_tar = glob.glob('./fab2/f2_gdsout/'+key_name+'/'+'*SF120*.gds')
            for i in range(0,len(gds_tar)) :
                    s_top1 = gds_tar[i].split('.gds')[0]
                    s_top = os.path.basename(s_top1)
                    out = './fab2/f2_gdsout/'+key_name+'/'+key_name+'/'+scell_name+".SF120"
                    with open (out,"w")as f:
                        f.write("File_Type\t\t\t \"GDS\"\n")
                        f.write("Hotspot_Name\t\t\t \"sf120_hori\"\n")
                        f.write("Hotspot_X\t\t\t \"14\"\n")
                        f.write("Hotspot_Y\t\t\t \"30\"\n")
                        f.write("Hotspot_Name\t\t\t \"sf120_vert\"\n")
                        f.write("Hotspot_X\t\t\t \"30\"\n")
                        f.write("Hotspot_Y\t\t\t \"46\"\n")  
                        f.write("Hotspot_End\n")
                        f.write("Version\t\t\t\t 9\n")
                        f.write("File\t\t\t\t \"$STD_KEY/%s/%s/%s.gds\"\n" %(pro,key_name,s_top))
                        f.write("Topstr\t\t\t\t \"%s\"\n" %(s_top))
                        f.write("BlTopStr\t\t\t \"NONE\"\n")
                        f.write("SizeLay\t\t\t\t -1\n")
                        f.write("SizeDT\t\t\t\t -1\n")
                        f.write("Strip\t\t\t\t 0\n")
                        f.write("Missing_OK\t\t\t 0\n")
                        f.write("Snap_OK\t\t\t\t 0\n")
                        f.write("Inhibit_Autosize\t\t 0\n")
                        f.write("X_Min\t\t\t\t \"0\"\n")
                        f.write("Y_Min\t\t\t\t \"0\"\n")
                        f.write("X_Max\t\t\t\t \"%s\"\n" %(x1_max))
                        f.write("Y_Max\t\t\t\t \"%s\"\n" %(y1_max))
                        f.write("SB_Ext\t\t\t\t 0\n")
                        f.write("SB_File_Loc\t\t\t \"NONE\"\n")
                        f.write("SB_Min_X\t\t\t 0\n")
                        f.write("SB_Min_Y\t\t\t 0\n")
                        f.write("SB_Max_X\t\t\t 0\n")
                        f.write("SB_Max_Y\t\t\t 0\n")
                        f.write("SB_Align\t\t\t \"CC\"\n")
                        f.write("Comment\t\t\t\t 0\n")
                        f.write("End_Processes\n")
                        f.close()
                    with open (t_out,"a")as f:
                        f.write("%s.gds\tS8000\t%s\t0\t0\t%s\t%s\t14/30\t30/46\n" %(s_top,s_top,x1_max,y1_max))              
        else:
            pass
    else:
        pass

if __name__ == '__main__':
    process  = "BD130S_60um"
    priority = [1,2,3]
    outlayer = [119,3,3]
    inlayer  = [77,77,2]
    key_type = ["OVERLAY_KY_M_2_0_PB_M_2_0_28_6","OVERLAY_AA_T_1_0_PB_M_2_0_28_6","OVERLAY_AA_T_1_0_NB_M_8_0_28_6"]
    boundary = [[63,3],[63],[63]]
    text     = ["70_0","75_11","70_0"]
    bl, br, = main(process,priority,outlayer,inlayer,key_type,boundary,text)