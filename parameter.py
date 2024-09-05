import numpy as np
import pandas as pd

GARMENT_INSULATION = {
    # Underwear
    "ยกทรง": .01,
    "กางชั้นเกงในผู้หญิง": .03,
    "กางชั้นเกงในผู้ชาย": .04,
    "เสื้อยืดซับใน": .08,
    "เสื้อบังทรงกึ่งยกทรง": .14,
    "กางเกงชั้นในขายาว": .15,
    "เสื้อชั้นในยาว": .2,
    # Footwear
    "ถุงเท้ากีฬา": .02,
    "ถุงน่อง": .02,
    "รองเท้าแตะคีบ หรือ สายรัด": .02,
    "รองเท้าทั่วไป": .02,
    "รองเท้าใส่ในบ้าน/Slippers": .03,
    "ถุงเท้ายาวถึงน่อง": .03,
    "ถุงเท้ายาวถึงเข่า": .06,
    "รองเท้าบูท": .1,
    # Shirts and Blouses
    "เสื้อแขนกุด/คอกว้าง": .12,
    "เสื้อกีฬาแขนสั้น": .17,
    "เสื้อเชิ้ตแขนสั้น": .19,
    "เสื้อเชิ้ตแขนยาว": .25,
    "เสื้อเชิ้ตแขนยาว (ผ้าสักหลาด)": .34,
    "เสื้อสเวตเชิ้ตแขนยาว": .34,
    # Trousers and Coveralls
    "กางเกงขาสั้น": .06,
    "กางเกงเดินเล่น": .08,
    "กางเกงขายาว (บาง)": .15,
    "กางเกงขายาว (หนา)": .24,
    "กางเกงวอร์ม": .28,
    "ชุดเอี๊ยม": .30,
    "ชุดหมี": .49,
    # Dress and Skirts
    "กระโปรง (บาง)": .14,
    "กระโปรง (หนา)": .23,
    "ชุดแขนกุดคอกว้าง (บาง)": .23,
    "ชุดแขนกุดคอกว้าง (หนา)": .27,
    "ชุดกระโปรงแขนสั้น (บาง)": .29,
    "ชุดกระโปรงแขนยาว (บาง)": .33,
    "ชุดกระโปรงแขนยาว (หนา)": .47,
    # Sweaters
    "เสื้อกั๊กไม่มีแขน (บาง)": .13,
    "เสื้อกั๊กไม่มีแขน (หนา)": .22,
    "เสื้อสเวตเตอร์แขนยาว (บาง)": .25,
    "เสื้อสเวตเตอร์แขนยาว (หนา)": .36,
    # Suit Jackets and Vests
    "เสื้อกั๊กไม่มีแขน (บาง)": .10,
    "เสื้อกั๊กไม่มีแขน (หนา)": .17,
    "เสื้อสูทกระดุมแถวเดียว (บาง)": .36,
    "เสื้อสูทกระดุมแถวเดียว (หนา)": .44,
    "เสื้อสูทกระดุมสองแถว (บาง)": .42,
    "เสื้อสูทกระดุมสองแถว (หนา)": .48,
    # Sleepwear and Robes
    "ชุดนอนแขนกุดสั้น (บาง)": .18,
    "ชุดนอนแขนกุดยาว (บาง)": .20,
    "ชุดคลุมโรงพยาบาลแขนสั้น": .31,
    "เสื้อคลุมแขนสั้น (บาง)": .34,
    "ชุดนอนแขนสั้น (บาง)": .42,
    "ชุดนอนแขนยาว (บาง)": .46,
    "ชุดคลุมแขนยาวสั้น (หนา)": .48,
    "ชุดนอนแขนยาว (หนา)": .57,
    "ชุดคลุมยาวแขนยาว (หนา)": .69,
}

CHAIR_INSULATION :dict = {
    "เก้าอีตาข่าย": .00,
    "เก้าอี้เหล็ก": .00,
    "เก้าอี้ไม้ที่มีที่วางแขน": .00,
    "เก้าอี้ไม้": .01,
    "เก้าอี้สำนักงาน": .1,
    "เก้าอี้ผู้บริหาร": .15,
    "ไม่ใช้งานเก้าอี้": .00,
}

METABOLIC_RATES = {
    "นอนหลับ": 0.7,
    "นอนเอนกาย": 0.8,
    "นั่งเฉย ๆ": 1.0,
    "ยืนสบาย ๆ": 1.2,
    "เดินบนพื้นราบที่ความเร็ว 0.9 ม./วินาที (3.2 กม./ชม.)": 2.0,
    "เดินบนพื้นราบที่ความเร็ว 1.2 ม./วินาที (4.3 กม./ชม.)": 2.6,
    "เดินบนพื้นราบที่ความเร็ว 1.8 ม./วินาที (6.8 กม./ชม.)": 3.8,
    "อ่านหนังสือ": 1.0,
    "เขียน": 1.0,
    "พิมพ์งาน": 1.1,
    "จัดแฟ้มแบบนั่ง": 1.2,
    "จัดแฟ้มแบบยืน": 1.4,
    "เดินไปมา": 1.7,
    "ยกของ/บรรจุของ": 2.1,
    "ขับรถยนต์": 1.0,
    "ขับรถยนต์ (จริงจัง)": 2.0,
    "ทำอาหาร": 1.6,
    "ทำความสะอาดบ้าน": 2.0,
    "ขยับแขนขา (หนัก)": 2.2,
    "งานเครื่องจักร (เลื่อย)": 1.8,
    "งานเครื่องจักรเบา": 2.0,
    "งานเครื่องจักรหนัก": 4.0,
    "ยกกระสอบ 50 กก.": 4.0,
    "ทำงานด้วยจอบและพลั่ว": 4.0,
    "เต้นรำ": 2.4,
    "ออกกำลังกาย": 3.0,
    "เทนนิส (เดี่ยว)": 3.6,
    "บาสเกตบอล": 5.0,
    "มวยปล้ำ (แข่งขัน)": 7.0
}

SENSATION_MAP = {
    '-3 (หนาว)': -3, 
    '-2 (เย็น)': -2, 
    '-1 (เย็นเล็กน้อย)': -1, 
    '0 (สบาย)': 0, 
    '1 (อุ่นเล็กน้อย)': 1, 
    '2  (อุ่น)': 2, 
    '3 (ร้อน)': 3
}

ASHRAE_55_COLUMNS: dict = {
    "ประทับเวลา": "Timestamp",
    "ที่อยู่อีเมล": "Email Address",
    "พ.ร.บ.คุ้มครองข้อมูลส่วนบุคคล (PDPA)": "PDPA",
    "หมายเลขการบันทึก:": "Record ID",
    "ชื่อ-นามสกุล:": "Full Name",
    "เพศ:": "Gender",
    "น้ำหนัก (กิโลกรัม):": "Weight (kg)",
    "ส่วนสูง (เซนติเมตร):": "Height (cm)",
    "อายุ:": "Age",
    "ห้อง หรือ สถานที่ทดลอง:": "Room Name",
    "เวลาเริ่มบันทึก:": "Start Time",
    "กิจกรรมที่จะทำ ณ ขณะทดลอง:": "Activity",
    "ผู้ทดสอบยอมรับอุณหภูมิของอากาศในห้อง ณ ขณะนี้ได้หรือไม่:": "Acceptable Temp",
    "ผู้ทดสอบ   อยากให้   อุณหภูมิของอากาศในห้องนี้เป็นอย่างไร:": "Desired Temp",
    "ผู้ทดสอบรู้สึกอย่างไรกับระดับการไหลเวียนของลมภายในห้อง:": "Airflow Satisfaction",
    "ผู้ทดสอบ   อยากให้   การไหลเวียนของลมในห้องนี้เป็นอย่างไร :": "Desired Airflow",
    "ผู้ทดสอบรู้สึกอย่างไรกับความชื้นภายในห้อง:": "Humidity Satisfaction",
    "ผู้ทดสอบ   อยากให้   ความชื้นของอากาศในห้องนี้เป็นอย่างไร:": "Desired Humidity",
    "ผู้ทดสอบนอนเปิดแอร์เป็นปกติหรือไม่:": "Air Conditioner Usage",
    "ชุดชั้นใน:": "Underwear",
    "สวมใส่เท้า:": "Footwear",
    "เสื้อเชิ้ตและเสื้อสตรี:": "Shirt and Blouse",
    "กางเกงและชุดเอี๊ยม:": "Trousers and Coveralls",
    "กางเกง:": "Trousers",
    "ชุดเดรสและกระโปรง:": "Dress and Skirts",
    "เสื้อสเวตเตอร์:": "Sweaters",
    "เสื้อสูทและเสื้อกั๊ก:": "Suit Jackets and Vests",
    "ชุดนอนและเสื้อคลุม:": "Sleepwear and Robes",
    "รูปแบบเก้าอี้ที่นั่ง ณ ห้องทดสอบ:": "Chair",
    "ข้อมูลสภาพร่างกายและกิจกรรมของผู้ใช้งาน (Occupant Data):": "Occupant Data",
}

REQUIRED_COLUMNS = ['Gender', 'Age', 'Air Conditioner Usage', 'Recorded Stamp', 'Weight (kg)', 'Height (cm)', 'BMI', 'BMR', 'Activity', 'Metabolic Rate', 'Insulator Score', 'Durations', 'Sensation Value']

COLUMNS_TYPE = {
    'Gender': 'category',
    'Age': 'int',
    'Air Conditioner Usage': 'category',
    'Recorded Stamp': 'datetime64[ns]',
    'Weight (kg)': 'float',
    'Height (cm)': 'float',
    'BMI': 'float',
    'BMR': 'float',
    'Activity': 'category',
    'Metabolic Rate': 'float',
    'Insulator Score': 'float',
    'Durations': 'int',
    'Sensation Value': 'category'
}

def pmv_ppd_calculator(row: pd.Series) -> tuple[float, float]:
    ta = row['TA Temp °C'] # Air Temperature
    tr = row['TG Temp °C']  # Mean Radiant Temperature
    rh = row['%RH °C']  # Relative Humidity
    vel = 0.1  # Air velocity in m/s (assumed constant)
    met = row['Metabolic Rate']  # Metabolic rate in met
    clo = row['Insulator Score']  # Clothing insulation in clo
    wme = 0  # External work in met (typically zero)
    
    # Calculate partial water vapor pressure (Pa)
    pa = rh * 10 * np.exp(16.6536 - 4030.183 / (ta + 235))
    
    # Calculate the heat transfer coefficient of the clothing
    icl = .155 * clo  # Thermal insulation of clothing in M2K/W
    m = met * 58.15  # Metabolic rate in W/m^2
    w = wme * 58.15  # External work in W/m^2
    mw = m - w  # Internal heat production in the human body

    # Calculate the clothing surface area factor
    if icl <= .078:
        fcl = 1 + 1.29 * icl
    else:
        fcl = 1.05 + .645 * icl

    # Calculate the heat transfer coefficient by forced convection
    hcf = 12.1 * np.sqrt(vel)
    
    # Calculate the operative temperature
    taa = ta + 273  # Air temperature in Kelvin
    tra = tr + 273  # Mean radiant temperature in Kelvin
    
    # - - - - - - - - - CACULATE SURFACE TEMPERATURE OF CLOTHING BY ITERATION - - - - - - - - - - - - - - - -
    tcla = taa + (35.5 - ta) / (3.5 * (6.45 * icl + 0.1))
    
    # Iterate to find tcl (clothing surface temperature)
    p1 = icl * fcl
    p2 = p1 * 3.96
    p3 = p1 * 100
    p4 = p1 * taa
    p5 = 308.7 - .028 * mw + p2 * np.power(tra / 100, 4)
    
    xn = tcla / 100
    xf = tcla / 50
    eps = .00015
    n = 0
    hc = hcf
    
    while np.abs(xn - xf) > eps:
        xf = (xf + xn) / 2
        hcn = 2.38 * np.power(np.abs(100.0 * xf - taa), .25)
        if hcf > hcn:
            hc = hcf
        else:
            hc = hcn
        xn = (p5 + p4 * hc - p2 * np.power(xf, 4)) / (100 + p3 * hc)
        n += 1
        if n > 150:
            raise ValueError("Max iterations exceeded in PMV calculation")
    
    tcl = 100 * xn - 273  # Clothing surface temperature in Celsius
    
    # - - - - - - - - - HEAT LOSS COMPONENTS - - - - - - - - - - - - - - - -
    hl1 = 3.05 * 0.001 * (5733 - 6.99 * mw - pa)  # Heat loss through skin
    hl2 = .42 * (mw - 58.15) if mw > 58.15 else 0  # Heat loss by sweating
    hl3 = 1.7 * .00001 * m * (5867 - pa)  # Latent respiration heat loss
    hl4 = .0014 * m * (34 - ta)  # Dry respiration heat loss
    hl5 = 3.96 * fcl * (np.power(xn, 4) - np.power(tra / 100, 4))  # Heat loss by radiation
    hl6 = fcl * hc * (tcl - ta)  # Heat loss by convection
    
    # Total heat loss
    l = mw - hl1 - hl2 - hl3 - hl4 - hl5 - hl6
    
    # - - - - - - - - - - - - - - - - CALCULATE PMV AND PPD - - - - - - - - - - - - - - - -
    pmv = (.303 * np.exp(-.036 * m) + .028) * l
    ppd = 100.0 - 95.0 * np.exp(-.03353 * np.power(pmv, 4) - .2179 * np.power(pmv, 2))
    return pmv, ppd