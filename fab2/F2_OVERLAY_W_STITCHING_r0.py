import gdstk,os
from fab2 import F2_MAKE_LETTER

def generate(priority,outlayer,inlayer,key_type,boundary,text):

    LAYER_NO    = []
    RETICLE_ID  = []
    DA_TONE     = []
    SL_TONE     = []
    DK_LAYER    = []
    DK_LAYER_NO = []
    boundary_shrink = ["V2","V3","V4","V5"]

    with open('./fab2/text/dicer.txt','r') as f:
        lines = f.readlines()
        for line in lines:
            line_st = line.strip()
            line_sp = line_st.split()
            if line_sp == []:
                pass
            elif line_sp[0] == "OVERTYPE":
                pass
            else:
                LAYER_NO.append(line_sp[0])
                RETICLE_ID.append(line_sp[1])         
                DA_TONE.append(line_sp[2])
                SL_TONE.append(line_sp[3])
        f.close()
    for i in range(0,len(RETICLE_ID)):
        layer = RETICLE_ID[i]
        tone = DA_TONE[i]
        layer_no = LAYER_NO[i]
        if tone == "DK" :
            DK_LAYER.append(layer)
            DK_LAYER_NO.append(layer_no)

    layer_out=(key_type.split('_')[1])
    drty_out=(key_type.split('_')[2])
    bar_out=(key_type.split('_')[3]+'.'+key_type.split('_')[4])
    layer_in=(key_type.split('_')[5])
    drty_in=(key_type.split('_')[6])
    bar_in=(key_type.split('_')[7]+'.'+key_type.split('_')[8])
    bar_xy=(key_type.split('_')[9])
    txy_f=(text.split('_')[0][2])
    no=str(priority)
   
    ## CELL_NAME_Define
    pre_in = gdstk.Cell("pre_in"+key_type)
    pre_out = gdstk.Cell("pre_out"+key_type)
    box_in = gdstk.Cell(no+"_IN_"+key_type)       # 1ST_OVERLAY_BOX_Define
    box_out = gdstk.Cell(no+"_OUT_"+key_type)
    
    in_1 = gdstk.Cell("in_1_text"+key_type)
    in_2 = gdstk.Cell("in_2_text"+key_type)
    pre_text = gdstk.Cell("pre_"+layer_in+"_"+str(inlayer))
    text_out = gdstk.Cell(no+"_TEXT_"+layer_in+"_"+str(inlayer))

    # OVERLAY_BOX drawing
    if float(bar_xy) == 32.0 and float(bar_in) < 8.0 :
        x1 = 3.25-(float(bar_out)/2)
        y1 = 6.5
        for i in range(0,2):
            out_x = gdstk.rectangle((x1,y1),(x1+float(bar_out),y1+float(19)), layer=int(outlayer))
            pre_out.add(out_x)
            x1 += 25.5
        x2 = 6.5
        y2 = 3.25-(float(bar_out)/2)
        for i in range(0,2):
            out_y = gdstk.rectangle((x2,y2),(x2+float(19),y2+float(bar_out)), layer=int(outlayer))
            pre_out.add(out_y)
            y2 += 25.5
        x3 = 10.75-(float(bar_in)/2)
        y3 = 12.5
        for i in range(0,2):
            in_x = gdstk.rectangle((x3,y3),(x3+float(bar_in),y3+float(7)), layer=int(inlayer))
            pre_in.add(in_x)
            x3 += 10.5
        x4 = 12.5
        y4 = 10.75-(float(bar_in)/2)
        for i in range(0,2):
            in_y = gdstk.rectangle((x4,y4),(x4+float(7),y4+float(bar_in)), layer=int(inlayer))
            pre_in.add(in_y)
            y4 += 10.5
    elif float(bar_xy) == 32.0 and float(bar_in) == 12.0 :
        x1 = 3.25-(float(bar_out)/2)
        y1 = 6.5
        for i in range(0,2):
            out_x = gdstk.rectangle((x1,y1),(x1+float(bar_out),y1+float(19)), layer=int(outlayer))
            pre_out.add(out_x)
            x1 += 25.5
        x2 = 6.5
        y2 = 3.25-(float(bar_out)/2)
        for i in range(0,2):
            out_y = gdstk.rectangle((x2,y2),(x2+float(19),y2+float(bar_out)), layer=int(outlayer))
            pre_out.add(out_y)
            y2 += 25.5
        x3 = 16-(float(bar_in)/2)
        y3 = 16-(float(bar_in)/2)
        for i in range(0,2):
            in_x = gdstk.rectangle((x3,y3),(x3+float(bar_in),y3+float(bar_in)), layer=int(inlayer))
            pre_in.add(in_x)
    elif float(bar_xy) == 32.0 and float(bar_in) == 10.0 :
        x1 = 4-(float(bar_out)/2)
        y1 = 6.5
        for i in range(0,2):
            out_x = gdstk.rectangle((x1,y1),(x1+float(bar_out),y1+float(19)), layer=int(outlayer))
            pre_out.add(out_x)
            x1 += 24
        x2 = 6.5
        y2 = 4-(float(bar_out)/2)
        for i in range(0,2):
            out_y = gdstk.rectangle((x2,y2),(x2+float(19),y2+float(bar_out)), layer=int(outlayer))
            pre_out.add(out_y)
            y2 += 24
        x3 = 16-(float(bar_in)/2)
        y3 = 16-(float(bar_in)/2)
        for i in range(0,2):
            in_x = gdstk.rectangle((x3,y3),(x3+float(bar_in),y3+float(bar_in)), layer=int(inlayer))
            pre_in.add(in_x)
    if layer_out in DK_LAYER :
        if float(bar_in) < 8.0 :
            x1 = 7.5
            y1 = 7.5
            blk_out = gdstk.rectangle((x1,y1),(x1+float(17),y1+float(17)), layer=int(outlayer))
            pre_out.add(blk_out)
            x1 = 0
            y1 = 0
            for i in range(0,2):
                blk_in1 = gdstk.rectangle((x1,y1),(x1+float(32),y1+float(6.5)), layer=int(outlayer))
                pre_in.add(blk_in1)
                y1 += 25.5
            x2 = 0
            y2 = 0
            for i in range(0,2):
                blk_in2 = gdstk.rectangle((x2,y2),(x2+float(6.5),y2+float(32)), layer=int(outlayer))
                pre_in.add(blk_in2)
                x2 += 25.5
        elif float(bar_in) == 10.0 :
            x1 = 8.5
            y1 = 8.5
            blk_out = gdstk.rectangle((x1,y1),(x1+float(15),y1+float(15)), layer=int(outlayer))
            pre_out.add(blk_out)
            x1 = 0.5
            y1 = 0.5
            for i in range(0,2):
                blk_in1 = gdstk.rectangle((x1,y1),(x1+float(31),y1+float(7)), layer=int(outlayer))
                pre_in.add(blk_in1)
                y1 += 24
            x2 = 0.5
            y2 = 0.5
            for i in range(0,2):
                blk_in2 = gdstk.rectangle((x2,y2),(x2+float(7),y2+float(31)), layer=int(outlayer))
                pre_in.add(blk_in2)
                x2 += 24
    else:
        pass

    # OVERLAY_BOX Trench/Mesa
    rect = gdstk.rectangle((0,0),(float(bar_xy),float(bar_xy))) 
    if drty_out == "T":  
        over_out = gdstk.boolean(rect,gdstk.Reference(pre_out),"not", layer=int(outlayer))
        box_out.add(*over_out)
    else:
        over_out = gdstk.boolean(rect,gdstk.Reference(pre_out),"and", layer=int(outlayer))
        box_out.add(*over_out)
    if drty_in == "T":
        over_in = gdstk.boolean(rect,gdstk.Reference(pre_in),"not", layer=int(inlayer))
        box_in.add(*over_in)
    else:
        over_in = gdstk.boolean(rect,gdstk.Reference(pre_in),"and",layer=int(inlayer))
        box_in.add(*over_in) 
    
    # W_OVERLAY_TEXT_Define  ## letter,layer_no,size_x,size_y,thin
    lay=(key_type.split('_')[1])
    bar_xy=(key_type.split('_')[9])
    txy=(text.split('_')[0][0])
    if txy !='7':
        txt_y = 12
    else:
        txt_y =10
    if lay == "BF" or lay == "BB":
        x1 = 14.8
        y1 = 1.5
        txt_out = gdstk.rectangle((x1,y1),(x1+float(2.4),y1+float(7)), layer=int(inlayer))
        pre_text.add(txt_out)
    elif lay =="GF" or lay == "BG":
        x1 = 12.4
        y1 = 1.5
        for i in range(0,2):
            txt_out = gdstk.rectangle((x1,y1),(x1+float(2.4),y1+float(7)), layer=int(inlayer))
            pre_text.add(txt_out)
            x1 += 4.8
    elif lay =="RF" or lay == "BR":
        x1 = 10
        y1 = 1.5
        for i in range(0,3):
            txt_out = gdstk.rectangle((x1,y1),(x1+float(2.4),y1+float(7)), layer=int(inlayer))
            pre_text.add(txt_out)
            x1 += 4.8
    elif lay =="YF" or lay == "BY":
        x1 = 7.6
        y1 = 1.5
        for i in range(0,4):
            txt_out = gdstk.rectangle((x1,y1),(x1+float(2.4),y1+float(7)), layer=int(inlayer))
            pre_text.add(txt_out)
            x1 += 4.8
    elif lay =="LL" or lay == "TP" or lay == "BP" or lay == "BL":
        x1 = 10
        y1 = 3.5
        txt_out = gdstk.rectangle((x1,y1),(x1+float(12),y1+float(3)), layer=int(inlayer))
        pre_text.add(txt_out)
    elif lay =="ML" or lay == "B1" or lay == "B2":
        x1 = 10
        y1 = 1
        for i in range(0,2):
            txt_out = gdstk.rectangle((x1,y1),(x1+float(12),y1+float(3)), layer=int(inlayer))
            pre_text.add(txt_out)
            y1 += 5
    else:
        bb_1 = (float(bar_xy) - ((float(txy)*2)+2))/2
        txy_half = (txt_y-float(txy))/2
        polygons = F2_MAKE_LETTER.main(layer_out[0],int(inlayer),txy,txy)
        try:
            in_1.add(*polygons)
        except:
            in_1.add(polygons)
        pre_text.add(gdstk.Reference(in_1,(float(bb_1),float(txy_half))))
        polygons = F2_MAKE_LETTER.main(layer_out[1],int(inlayer),txy,txy)
        try:
            in_2.add(*polygons)
        except:
            in_2.add(polygons)
        pre_text.add(gdstk.Reference(in_2,(float(bb_1)+float(txy)+2,float(txy_half))))

    # 1ST_OVERLAY_TEXT_Define  ## letter,layer_no,size_x,size_y,thin
    rect = gdstk.rectangle((0,0),(float(bar_xy),txt_y))
    if drty_in == "T":
        text = gdstk.boolean(rect,gdstk.Reference(pre_text),"not",layer=int(inlayer))
        text_out.add(*text) 
    else:
        text = gdstk.boolean(rect,gdstk.Reference(pre_text),"and",layer=int(inlayer))
        text_out.add(*text)

   # Boundary
    for i in range(0,len(boundary)):
        if layer_out in boundary_shrink :
            if boundary[i] == 63:
                bound = gdstk.rectangle((0,0),(float(bar_xy),(float(bar_xy))), layer=int(boundary[i]))
                box_in.add(bound)
                box_out.add(bound)
                bound2 = gdstk.rectangle((0,0),(float(bar_xy),10),layer=int(boundary[i]))
                text_out.add(bound2)
            else:
                bound = gdstk.rectangle((2,2),(float(bar_xy)-2,float(bar_xy)-2), layer=int(boundary[i]))
                box_in.add(bound)
                box_out.add(bound)
                bound2 = gdstk.rectangle((2,1),(float(bar_xy)-2,9),layer=int(boundary[i]))
                text_out.add(bound2)
        else:
            bound = gdstk.rectangle((0,0),(float(bar_xy),(float(bar_xy))), layer=int(boundary[i]))
            box_in.add(bound)
            box_out.add(bound)
            bound2 = gdstk.rectangle((0,0),(float(bar_xy),10),layer=int(boundary[i]))
        text_out.add(bound2)  
    return box_in, box_out, text_out

def start(priority,outlayer,inlayer,key_type,boundary,text,inboxlib,outboxlib,cnt):
    no=str(priority)
    #inbox = gdstk.Cell(no+"_IN_"+key_type) # cell 생성
    #outbox = gdstk.Cell(no+"_OUT_"+key_type) # cell 생성
    unique_id = str(priority) + "_" + key_type + "_" + str(cnt)
    inbox = gdstk.Cell(unique_id + "_IN")
    outbox = gdstk.Cell(unique_id + "_OUT")
    box_in, box_out, text_out = generate(priority,outlayer,inlayer,key_type,boundary,text)
    inboxlib.add(box_in,text_out)
    outboxlib.add(box_out,text_out)
    txy=(text.split('_')[0][0])
    if txy != '7':
        txt_y = 12
    else:
        txt_y =10
    inbox.add(gdstk.Reference(box_in,(0,txt_y)))
    inbox.add(gdstk.Reference(text_out,(0,0)))
    outbox.add(gdstk.Reference(box_out,(0,txt_y)))
    outbox.add(gdstk.Reference(text_out,(0,0)))
    return inbox, outbox

if __name__ == "__main__":
    priority = 1
    outlayer = 13
    inlayer = 13
    key_type = "WOVERLAY_V2_M_1_5_V2_M_1_5_32_7"
    boundary = [63,14]  # list Type
    text      = "72K_0"
    inlib = gdstk.Library()
    outlib = gdstk.Library()
    in_1st = inlib.new_cell("inbox_top_cell")
    out_1st = outlib.new_cell("outbox_top_cell")
    in_1st, out_1st = start(priority,outlayer,inlayer,key_type,boundary,text,inlib,outlib)
    inlib.write_gds("in_output.gds")
    outlib.write_gds("out_output.gds")