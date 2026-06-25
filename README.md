# CSTU-SPARK-CAMP-IN-AI

ยินดีต้อนรับสู่คลังข้อมูลหลักสำหรับโครงการ **CSTU Spark Camp in AI** ซึ่งรวบรวมซอร์สโค้ด, ข้อมูลเวิร์กชอป (Workshops), ใบงาน (Labs) และระบบจำลองต่าง ๆ ที่พัฒนาขึ้นในกิจกรรมการเรียนรู้ด้านปัญญาประดิษฐ์ (AI) และวิทยาการข้อมูล (Data Science) ณ ภาควิชาวิทยาการคอมพิวเตอร์ คณะวิทยาศาสตร์และเทคโนโลยี มหาวิทยาลัยธรรมศาสตร์

---

## 📂 โครงสร้างและเนื้อหาภายในคลังข้อมูล (Repository Structure)

โปรเจกต์นี้ถูกแบ่งการเรียนรู้ออกตามหัวข้อและลำดับวัน (Timeline) ดังต่อไปนี้:

### 📅 June 4: Foundation of Data Science & Python Basics
เน้นการปูพื้นฐานการจัดการข้อมูลด้วยภาษา Python และการวิเคราะห์ข้อมูลเบื้องต้น (Exploratory Data Analysis)
* **`June4/02_1_KU_Eng_TUCS_Python_Basic_Data_Structures.py`**: ไฟล์สรุปโครงสร้างข้อมูลพื้นฐานใน Python (Lists, Tuples, Sets, Dicts)
* **`June4/code/`**: รวบรวมแบบฝึกหัดและเฉลยการจัดการข้อมูลเชิงปฏิบัติการ
    * `Lab1_Matplotlib.py` & `ALab1_Matplotlib.py`: การสร้างกราฟและการทำ Data Visualization 📈
    * `Lab2_Dictionaries_&_Pandas.py` & `ALab2_Dictionaries_&_Pandas.py`: การใช้งานคลังไลบรารี Pandas ในการจัดการข้อมูลโครงสร้างตาราง 📊
    * `Lab3_Logic,_Control_Flow...` & `ALab3_...`: การประยุกต์ใช้เงื่อนไข, การกรองข้อมูล (Data Filtering) และการวนลูป (Loops)
* **`June4/datasets/`**: ชุดข้อมูลประกอบการทำโมเดลและวิเคราะห์
    * `condo_price.csv`: ชุดข้อมูลราคาคอนโดมิเนียมสำหรับการทำ Regression Analysis
    * `lung_cancer.csv`: ชุดข้อมูลผู้ป่วยมะเร็งปอดสำหรับการทำ Classification

### 📅 June 5: Deep Learning & Natural Language Processing (NLP)
มุ่งเน้นการทำความเข้าใจสถาปัตยกรรมโครงข่ายประสาทเทียม (Neural Networks) และแนวคิดเริ่มต้นของโมเดลภาษา
* **`June5/session_1_language_model_concept_complete.ipynb`**: สมุดบันทึกการเรียนรู้แนวคิดพื้นฐานและการทำงานของ Language Models
* **`June5/session_2_data_preparation_pipeline_complete.ipynb`**: ท่อลำเลียงข้อมูล (Data Pipeline) และเทคนิคการจัดเตรียม Text Data ก่อนนำไปเทรนโมเดล AI
* **`June5/session_3_training_evaluating_fnn_complete.ipynb`**: ขั้นตอนการสร้าง, ฝึกสอน (Training) และประเมินผล (Evaluating) โมเดลโครงข่ายประสาทเทียมชนิด Feedforward Neural Network (FNN) 🧠

### 📅 June 9: Computer Vision & Google Cloud Integration
การประยุกต์ใช้ AI ในงานด้านการมองเห็นของคอมพิวเตอร์และการเชื่อมต่อระบบคลาวด์
* **`june9/workshop1/A2A_ADK_CV.ipynb`**: เวิร์กชอปโมเดลด้าน Computer Vision (CV) และการประยุกต์ใช้งานร่วมกับชุดพัฒนาแอปพลิเคชัน
* **`june9/templates/template.html`**: โครงสร้างหน้าเว็บ Frontend สำหรับแสดงผลและเชื่อมต่อบริการ AI Web App
* **`june9/requirements.txt`**: รายการไลบรารีและ Dependencies ทั้งหมดที่จำเป็นสำหรับการรันระบบบนระบบปฏิบัติการคลาวด์ (Google Cloud / Local Instance)

---

## 🛠️ การติดตั้งและเริ่มต้นใช้งาน (Installation & Getting Started)

### 1. การเตรียมสภาพแวดล้อม (Prerequisites)
ตรวจสอบให้แน่ใจว่าได้ติดตั้ง Python (เวอร์ชัน 3.9 ขึ้นไป) และตั้งค่า Virtual Environment เรียบร้อยแล้ว

```bash
# Clone คลังข้อมูลมายังเครื่องของคุณ
git clone [https://github.com/your-username/cstu-spark-camp-in-ai.git](https://github.com/your-username/cstu-spark-camp-in-ai.git)
cd cstu-spark-camp-in-ai

# สร้าง Virtual Environment (แนะนำ)
python -m venv venv
source venv/bin/activate  # สำหรับ macOS/Linux
# หรือ venv\Scripts\activate  # สำหรับ Windows
