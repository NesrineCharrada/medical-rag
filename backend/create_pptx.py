from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

def add_title_slide(title, subtitle):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = RGBColor(26, 26, 46)
    shape.line.fill.background()
    txBox = slide.shapes.add_textbox(Inches(0.5), Inches(2.5), Inches(12), Inches(1.5))
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(54)
    p.font.bold = True
    p.font.color.rgb = RGBColor(0, 212, 255)
    p.alignment = PP_ALIGN.CENTER
    txBox2 = slide.shapes.add_textbox(Inches(0.5), Inches(4), Inches(12), Inches(1))
    tf2 = txBox2.text_frame
    p2 = tf2.paragraphs[0]
    p2.text = subtitle
    p2.font.size = Pt(28)
    p2.font.color.rgb = RGBColor(150, 150, 150)
    p2.alignment = PP_ALIGN.CENTER

def add_content_slide(title, bullets):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = RGBColor(26, 26, 46)
    shape.line.fill.background()
    txBox = slide.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(12), Inches(1))
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(40)
    p.font.bold = True
    p.font.color.rgb = RGBColor(0, 212, 255)
    txBox2 = slide.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(11), Inches(5))
    tf2 = txBox2.text_frame
    for i, bullet in enumerate(bullets):
        if i == 0:
            p = tf2.paragraphs[0]
        else:
            p = tf2.add_paragraph()
        p.text = bullet
        p.font.size = Pt(24)
        p.font.color.rgb = RGBColor(220, 220, 220)
        p.space_after = Pt(15)

def add_comparison_slide(title, data1, data2):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = RGBColor(26, 26, 46)
    shape.line.fill.background()
    txBox = slide.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(12), Inches(1))
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(40)
    p.font.bold = True
    p.font.color.rgb = RGBColor(0, 212, 255)
    box1 = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.8), Inches(5.5), Inches(5))
    box1.fill.solid()
    box1.fill.fore_color.rgb = RGBColor(30, 30, 50)
    box1.line.color.rgb = RGBColor(0, 255, 136)
    txBox1 = slide.shapes.add_textbox(Inches(1), Inches(2), Inches(5), Inches(4.5))
    tf1 = txBox1.text_frame
    for i, line in enumerate(data1):
        if i == 0:
            p = tf1.paragraphs[0]
            p.font.size = Pt(28)
            p.font.bold = True
            p.font.color.rgb = RGBColor(0, 255, 136)
        else:
            p = tf1.add_paragraph()
            p.font.size = Pt(20)
            p.font.color.rgb = RGBColor(200, 200, 200)
        p.text = line
        p.space_after = Pt(10)
    box2 = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7), Inches(1.8), Inches(5.5), Inches(5))
    box2.fill.solid()
    box2.fill.fore_color.rgb = RGBColor(30, 30, 50)
    box2.line.color.rgb = RGBColor(100, 100, 100)
    txBox2 = slide.shapes.add_textbox(Inches(7.2), Inches(2), Inches(5), Inches(4.5))
    tf2 = txBox2.text_frame
    for i, line in enumerate(data2):
        if i == 0:
            p = tf2.paragraphs[0]
            p.font.size = Pt(28)
            p.font.bold = True
            p.font.color.rgb = RGBColor(255, 71, 87)
        else:
            p = tf2.add_paragraph()
            p.font.size = Pt(20)
            p.font.color.rgb = RGBColor(200, 200, 200)
        p.text = line
        p.space_after = Pt(10)

add_title_slide("Medical Test Analyzer", "AI-Powered Blood Test Analysis with RAG")
add_content_slide("The Problem", ["Doctors spend too much time reading medical test results", "Cloud AI solutions raise privacy concerns", "Commercial APIs are expensive", "Need for fast, local, private analysis"])
add_content_slide("Our Solution", ["100% Local AI System - No cloud, no API costs", "OCR: Extract text from medical images", "LLM: Automatic analysis and summarization", "RAG: Ask questions about results", "Privacy: Data never leaves your computer"])
add_content_slide("System Architecture", ["Image Upload -> Tesseract OCR -> Text", "Text -> ChromaDB -> Vector Embeddings", "Query -> Ollama LLM -> AI Response", "Frontend: React + Vite", "Backend: FastAPI Python"])
add_content_slide("Technology Stack", ["OCR: Tesseract 5.4.0", "LLM: Ollama + llama3.2", "RAG: ChromaDB + nomic-embed-text", "Backend: FastAPI", "Frontend: React 18 + Vite"])
add_comparison_slide("Model Benchmark", ["llama3.2 (WINNER)", "Size: 2 GB", "Time: 2.18s", "Words: 79", "Accuracy: 85%"], ["meditron:7b", "Size: 3.8 GB", "Time: 7.2s", "Words: 23", "Accuracy: 30%"])
add_content_slide("Key Results", ["100% Local Processing", "2.18s Response Time", "0 API Costs", "85% Accuracy", "Complete Privacy"])
add_content_slide("Conclusion", ["Built a local Medical RAG system", "OCR + LLM + RAG combined", "llama3.2 outperforms meditron:7b", "Fast, private, cost-effective", "Future: PDF support, multi-language"])
add_title_slide("Thank You!", "Questions?")

prs.save('Medical_RAG_Presentation.pptx')
print("Done! File: Medical_RAG_Presentation.pptx")
