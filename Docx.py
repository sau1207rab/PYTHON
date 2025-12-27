from docx import Document
from docx.shared import Pt

# Create Document
doc = Document()

# Title and Contact Info
doc.add_heading('Saurabh Kushwaha', level=1)
doc.add_paragraph('Junior Software Developer')
doc.add_paragraph('📞 +91-8970785063 | 📧 saurabhkushwah209@gmail.com')
doc.add_paragraph('📍 Navi Mumbai, India | 🌐 LinkedIn: https://www.linkedin.com/in/saurabhkushwah209')

# Professional Summary
doc.add_heading('Professional Summary', level=2)
doc.add_paragraph(
    "Motivated and detail-oriented Junior Software Developer with hands-on experience in enhancing cloud-based "
    "applications, building responsive web interfaces, and developing data-driven solutions. Skilled in Oracle Cloud "
    "tools, JavaScript, and SQL with a solid foundation in software engineering and data analytics. Eager to contribute "
    "to dynamic teams and deliver impactful, scalable solutions."
)

# Technical Skills
doc.add_heading('Technical Skills', level=2)
doc.add_paragraph(
    "• Programming: JavaScript, Java, Python, HTML, CSS\n"
    "• Tools & Platforms: Oracle Visual Builder Studio (VBS), Oracle BI Publisher, Oracle Sales & Service Cloud\n"
    "• Database & Reporting: SQL, XML, MS Excel, MS PowerPoint\n"
    "• Soft Skills: Problem-solving, Team Collaboration, Adaptability"
)

# Certifications
doc.add_heading('Certifications', level=2)
doc.add_paragraph("• Microsoft Certified: Azure Fundamentals")

# Work Experience
doc.add_heading('Work Experience', level=2)
doc.add_paragraph(
    "Junior Software Developer\n"
    "Suavis India Software Services Pvt. Ltd. – Navi Mumbai\n"
    "Nov 2024 – Present\n"
    "- Enhanced Oracle Sales and Service Cloud functionality by customizing App UIs, creating custom objects, and implementing action chains using JavaScript within Oracle Visual Builder Studio (VBS).\n"
    "- Improved user workflows and system efficiency through UI modifications and logic enhancements.\n"
    "- Created and managed XML reports by writing SQL queries in Oracle Database Catalog and converting them to MS Word format using Oracle BI Publisher.\n"
    "- Demonstrated a strong understanding of Oracle Cloud architecture and contributed to building scalable enterprise components."
)

# Projects
doc.add_heading('Projects', level=2)

doc.add_paragraph(
    "Cryptocurrency Trading Information Website\n"
    "Duration: 120 Days | Tech Stack: HTML, CSS, JavaScript, APIs (Crypto & News)\n"
    "- Developed a platform displaying live cryptocurrency data such as prices, market news, and trends using third-party APIs.\n"
    "- Designed a responsive UI for real-time user interaction and decision-making support."
)

doc.add_paragraph(
    "Online Grocery Management System\n"
    "Duration: 3 Months | Tech Stack: HTML, CSS, Bootstrap, JavaScript\n"
    "- Built a user-friendly web-based grocery store application allowing users to browse, search, and purchase items.\n"
    "- Included modules for inventory display, cart management, and responsive design for mobile users."
)

doc.add_paragraph(
    "Employee Information System\n"
    "Duration: 3 Weeks | Tech Stack: Python, SQL\n"
    "- Designed a system to store and manage employee data, including attendance and salary records.\n"
    "- Enabled report generation and decision-making through structured data handling and queries."
)

# Education
doc.add_heading('Education', level=2)
doc.add_paragraph(
    "2024 – MCA (Master of Computer Applications)\n"
    "Dr. A.P.J. Abdul Kalam Technical University, Lucknow\n\n"
    "2022 – B.Sc in Computer Science\n"
    "K. J. Somaiya College of Science & Commerce, Mumbai\n\n"
    "2019 – 12th Grade (CBSE)\n"
    "English Medium | Scored: 60.5%"
)

# Additional Information
doc.add_heading('Additional Information', level=2)
doc.add_paragraph("• Languages: English, Hindi")

# Save the document
doc.save("Saurabh_Kushwaha_Resume.docx")
