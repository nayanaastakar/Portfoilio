from django.db import migrations


def load_projects(apps, schema_editor):
    Project = apps.get_model('portfolio', 'Project')
    Project.objects.all().delete()
    
    projects = [
        {
            'title': 'FinGuard – AI-Powered Financial Fraud Analytics',
            'description': 'End-to-end financial analytics & fraud detection engine analyzing transaction streams, detecting anomalies with machine learning, and integrating structured SQL databases.',
            'github_url': 'https://github.com/nayanaastakar/FinGuard-API-Intelligent-Financial-Stability-Advisor',
            'technologies': 'Python, Pandas, MySQL, Machine Learning, Django',
            'featured': True,
            'order': 1,
        },
        {
            'title': 'CloudGuard – AI-Assisted Cloud-Native DevSecOps Monitoring Platform',
            'description': 'Cloud-native Kubernetes monitoring & container security platform featuring real-time cluster visualization, Trivy vulnerability scanning, and AI-assisted remediation suggestions.',
            'github_url': 'https://github.com/nayanaastakar/CloudGuard-An-AI-Assisted-Cloud-Native-DevSecOps-Monitoring-and-Intelligent-Remediation-Platform',
            'technologies': 'Python, FastAPI, Kubernetes, Docker, React, TypeScript, Helm, Trivy',
            'featured': True,
            'order': 2,
        },
        {
            'title': 'Graph-Based Network Anomaly & Fraud Detection System',
            'description': 'Interactive graph theory demonstration platform using Cytoscape.js, Kosaraju\'s Strongly Connected Components (SCC), and BFS traversal to uncover money laundering and fraud rings.',
            'github_url': 'https://github.com/nayanaastakar/Fraud-Detection-System',
            'technologies': 'Python, React, Cytoscape.js, Kosaraju Algorithm, BFS',
            'featured': True,
            'order': 3,
        },
        {
            'title': 'Intelligent Traffic Safety System',
            'description': 'Computer vision traffic safety and violation monitoring system with automated license plate recognition (ALPR), vehicle detection using YOLO, and OCR processing.',
            'github_url': 'https://github.com/nayanaastakar/Intelligent-Traffic-Safety-System',
            'technologies': 'Python, OpenCV, YOLO, OCR, Computer Vision',
            'featured': True,
            'order': 4,
        },
        {
            'title': 'MotoPulse 360 – Sales, Inventory & Profitability Analytics',
            'description': 'Comprehensive business analytics system performing automated ETL, SQL-driven profitability extraction, and interactive Power BI decision dashboards.',
            'github_url': 'https://github.com/nayanaastakar/MotoPulse-360-Sales-Inventory-Profitability-Analytics',
            'technologies': 'Python, Pandas, MySQL, SQL Analytics, Power BI',
            'featured': True,
            'order': 5,
        },
        {
            'title': 'Timeless Tales – Online Bookstore',
            'description': 'Full-featured web-based bookstore application featuring catalog management, user order tracking, responsive frontend, and transactional MySQL persistence.',
            'github_url': 'https://github.com/nayanaastakar/Timeless-Tales',
            'technologies': 'Python, Django, HTML5, CSS3, JavaScript, MySQL',
            'featured': True,
            'order': 6,
        },
        {
            'title': 'PhotoLab – Image Processing & Analysis Studio',
            'description': 'Interactive computer vision photo enhancement and analysis studio with real-time RGB/grayscale histogram comparison and statistical pixel change metrics.',
            'github_url': 'https://github.com/nayanaastakar/Photo-Lab',
            'technologies': 'Python, Streamlit, OpenCV, PIL, NumPy',
            'featured': False,
            'order': 7,
        },
        {
            'title': 'HeartBridge NGO Donation Platform',
            'description': 'Transparent wish fulfillment and donation management web platform connecting verified charitable donors with beneficiaries in real time.',
            'github_url': 'https://github.com/nayanaastakar/HeartBridge-NGO-platform',
            'technologies': 'JavaScript, Django, Full Stack, Bootstrap',
            'featured': False,
            'order': 8,
        },
        {
            'title': 'Heart Disease Prediction using Machine Learning',
            'description': 'Predictive healthcare machine learning model trained on Kaggle clinical datasets with comparative evaluation of classification algorithms.',
            'github_url': 'https://github.com/nayanaastakar/Heart-Disease-Prediction',
            'technologies': 'Python, Scikit-learn, Machine Learning, Pandas',
            'featured': False,
            'order': 9,
        },
    ]
    
    for project in projects:
        Project.objects.create(**project)


def reverse_projects(apps, schema_editor):
    Project = apps.get_model('portfolio', 'Project')
    Project.objects.all().delete()


class Migration(migrations.Migration):

    dependencies = [
        ('portfolio', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(load_projects, reverse_projects),
    ]
