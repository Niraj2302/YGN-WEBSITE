from flask import Flask, render_template_string, request, jsonify
from datetime import datetime
import json
import os

app = Flask(__name__)

# HTML Template (Complete)
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>YGN Technologies - Transform Your Career in the USA</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.6;
            color: #333;
            overflow-x: hidden;
        }

        /* Header & Navigation */
        header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            position: fixed;
            width: 100%;
            top: 0;
            z-index: 1000;
            box-shadow: 0 2px 20px rgba(0,0,0,0.1);
        }

        nav {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 1.2rem 5%;
            max-width: 1400px;
            margin: 0 auto;
        }

        .logo {
            font-size: 1.8rem;
            font-weight: bold;
            letter-spacing: 1px;
        }

        .nav-links {
            display: flex;
            list-style: none;
            gap: 2rem;
        }

        .nav-links a {
            color: white;
            text-decoration: none;
            font-weight: 500;
            transition: all 0.3s;
            padding: 0.5rem 1rem;
            border-radius: 5px;
        }

        .nav-links a:hover {
            background: rgba(255,255,255,0.2);
        }

        .menu-toggle {
            display: none;
            flex-direction: column;
            cursor: pointer;
        }

        .menu-toggle span {
            width: 25px;
            height: 3px;
            background: white;
            margin: 3px 0;
            transition: 0.3s;
        }

        /* Hero Section */
        .hero {
            margin-top: 70px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 100px 5% 80px;
            text-align: center;
            position: relative;
            overflow: hidden;
        }

        .hero::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 120"><path d="M321.39,56.44c58-10.79,114.16-30.13,172-41.86,82.39-16.72,168.19-17.73,250.45-.39C823.78,31,906.67,72,985.66,92.83c70.05,18.48,146.53,26.09,214.34,3V0H0V27.35A600.21,600.21,0,0,0,321.39,56.44Z" fill="rgba(255,255,255,0.1)"/></svg>') repeat-x;
            opacity: 0.3;
        }

        .hero-content {
            max-width: 900px;
            margin: 0 auto;
            position: relative;
            z-index: 1;
        }

        .hero h1 {
            font-size: 3.5rem;
            margin-bottom: 1.5rem;
            animation: fadeInUp 1s ease;
        }

        .hero p {
            font-size: 1.3rem;
            margin-bottom: 2rem;
            opacity: 0.95;
            animation: fadeInUp 1s ease 0.2s both;
        }

        .cta-buttons {
            display: flex;
            gap: 1rem;
            justify-content: center;
            animation: fadeInUp 1s ease 0.4s both;
        }

        .btn {
            padding: 1rem 2.5rem;
            border: none;
            border-radius: 50px;
            font-size: 1.1rem;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s;
            text-decoration: none;
            display: inline-block;
        }

        .btn-primary {
            background: white;
            color: #667eea;
        }

        .btn-primary:hover {
            transform: translateY(-3px);
            box-shadow: 0 10px 25px rgba(0,0,0,0.2);
        }

        .btn-secondary {
            background: transparent;
            color: white;
            border: 2px solid white;
        }

        .btn-secondary:hover {
            background: white;
            color: #667eea;
        }

        /* Locations Section */
        .locations {
            padding: 80px 5%;
            background: #f8f9fa;
            text-align: center;
        }

        .section-title {
            font-size: 2.5rem;
            margin-bottom: 1rem;
            color: #667eea;
        }

        .section-subtitle {
            font-size: 1.2rem;
            color: #666;
            margin-bottom: 3rem;
        }

        .location-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 2rem;
            max-width: 1200px;
            margin: 0 auto;
        }

        .location-card {
            background: white;
            padding: 2rem;
            border-radius: 15px;
            box-shadow: 0 5px 20px rgba(0,0,0,0.1);
            transition: all 0.3s;
            cursor: pointer;
        }

        .location-card:hover {
            transform: translateY(-10px);
            box-shadow: 0 15px 40px rgba(102,126,234,0.3);
        }

        .location-icon {
            font-size: 3rem;
            margin-bottom: 1rem;
        }

        .location-card h3 {
            font-size: 1.5rem;
            margin-bottom: 0.5rem;
            color: #333;
        }

        .location-card p {
            color: #666;
        }

        /* Services Section */
        .services {
            padding: 80px 5%;
            max-width: 1400px;
            margin: 0 auto;
        }

        .services-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 2.5rem;
            margin-top: 3rem;
        }

        .service-card {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 2.5rem;
            border-radius: 20px;
            position: relative;
            overflow: hidden;
            transition: all 0.3s;
        }

        .service-card::before {
            content: '';
            position: absolute;
            top: -50%;
            right: -50%;
            width: 200%;
            height: 200%;
            background: radial-gradient(circle, rgba(255,255,255,0.1) 0%, transparent 70%);
            transition: all 0.5s;
        }

        .service-card:hover::before {
            top: -30%;
            right: -30%;
        }

        .service-card:hover {
            transform: scale(1.05);
        }

        .service-icon {
            font-size: 3rem;
            margin-bottom: 1.5rem;
        }

        .service-card h3 {
            font-size: 1.8rem;
            margin-bottom: 1rem;
        }

        .service-card p {
            font-size: 1.05rem;
            line-height: 1.8;
            opacity: 0.95;
        }

        .service-card .learn-more {
            margin-top: 1.5rem;
            padding: 0.7rem 1.5rem;
            background: white;
            color: #667eea;
            border: none;
            border-radius: 25px;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s;
        }

        .service-card .learn-more:hover {
            transform: translateY(-2px);
            box-shadow: 0 5px 15px rgba(0,0,0,0.2);
        }

        /* Modal Styles */
        .modal {
            display: none;
            position: fixed;
            z-index: 2000;
            left: 0;
            top: 0;
            width: 100%;
            height: 100%;
            overflow: auto;
            background-color: rgba(0,0,0,0.7);
            animation: fadeIn 0.3s ease;
        }

        .modal-content {
            background: white;
            margin: 3% auto;
            padding: 0;
            border-radius: 20px;
            max-width: 900px;
            width: 90%;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            animation: slideDown 0.4s ease;
            max-height: 90vh;
            overflow-y: auto;
        }

        .modal-header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 2rem;
            border-radius: 20px 20px 0 0;
            position: relative;
        }

        .modal-header h2 {
            margin: 0;
            font-size: 2rem;
        }

        .modal-header .modal-icon {
            font-size: 3rem;
            margin-bottom: 0.5rem;
        }

        .close {
            color: white;
            position: absolute;
            top: 1.5rem;
            right: 2rem;
            font-size: 2.5rem;
            font-weight: bold;
            cursor: pointer;
            transition: all 0.3s;
        }

        .close:hover {
            transform: scale(1.2);
        }

        .modal-body {
            padding: 2.5rem;
        }

        .process-timeline {
            position: relative;
            padding-left: 2rem;
        }

        .process-timeline::before {
            content: '';
            position: absolute;
            left: 0;
            top: 0;
            bottom: 0;
            width: 3px;
            background: linear-gradient(to bottom, #667eea, #764ba2);
        }

        .timeline-item {
            position: relative;
            margin-bottom: 2.5rem;
            padding-left: 2rem;
        }

        .timeline-item::before {
            content: '';
            position: absolute;
            left: -2.5rem;
            top: 0;
            width: 20px;
            height: 20px;
            border-radius: 50%;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            box-shadow: 0 0 0 4px white, 0 0 0 6px #667eea;
        }

        .timeline-item h3 {
            color: #667eea;
            margin-bottom: 0.5rem;
            font-size: 1.3rem;
        }

        .timeline-item p {
            color: #666;
            line-height: 1.8;
            margin-bottom: 0.8rem;
        }

        .example-box {
            background: #f8f9fa;
            border-left: 4px solid #667eea;
            padding: 1.5rem;
            border-radius: 10px;
            margin-top: 1rem;
        }

        .example-box h4 {
            color: #667eea;
            margin-bottom: 0.8rem;
            font-size: 1.1rem;
        }

        .example-box ul {
            margin-left: 1.5rem;
            color: #555;
        }

        .example-box ul li {
            margin-bottom: 0.5rem;
            line-height: 1.6;
        }

        .highlight-box {
            background: linear-gradient(135deg, rgba(102,126,234,0.1) 0%, rgba(118,75,162,0.1) 100%);
            padding: 1.5rem;
            border-radius: 10px;
            margin: 1.5rem 0;
        }

        .highlight-box h4 {
            color: #667eea;
            margin-bottom: 1rem;
        }

        .cta-box {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 2rem;
            border-radius: 15px;
            text-align: center;
            margin-top: 2rem;
        }

        .cta-box h3 {
            margin-bottom: 1rem;
        }

        .cta-box .btn {
            background: white;
            color: #667eea;
            margin-top: 1rem;
        }

        @keyframes fadeIn {
            from { opacity: 0; }
            to { opacity: 1; }
        }

        @keyframes slideDown {
            from {
                opacity: 0;
                transform: translateY(-50px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        /* Process Section */
        .process {
            padding: 80px 5%;
            background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        }

        .process-steps {
            display: flex;
            justify-content: space-around;
            flex-wrap: wrap;
            gap: 2rem;
            max-width: 1200px;
            margin: 3rem auto 0;
        }

        .step {
            flex: 1;
            min-width: 200px;
            text-align: center;
            position: relative;
        }

        .step-number {
            width: 80px;
            height: 80px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 2rem;
            font-weight: bold;
            margin: 0 auto 1.5rem;
            box-shadow: 0 10px 30px rgba(102,126,234,0.3);
        }

        .step h3 {
            font-size: 1.3rem;
            margin-bottom: 0.5rem;
            color: #333;
        }

        .step p {
            color: #666;
        }

        /* Stats Section */
        .stats {
            padding: 80px 5%;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
        }

        .stats-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 3rem;
            max-width: 1200px;
            margin: 3rem auto 0;
            text-align: center;
        }

        .stat-item {
            animation: countUp 2s ease-out;
        }

        .stat-number {
            font-size: 3.5rem;
            font-weight: bold;
            margin-bottom: 0.5rem;
        }

        .stat-label {
            font-size: 1.2rem;
            opacity: 0.9;
        }

        /* Testimonials Section */
        .testimonials {
            padding: 80px 5%;
            background: #f8f9fa;
            text-align: center;
        }

        .testimonial-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 2rem;
            max-width: 1200px;
            margin: 3rem auto 0;
        }

        .testimonial-card {
            background: white;
            padding: 2.5rem;
            border-radius: 20px;
            box-shadow: 0 5px 20px rgba(0,0,0,0.1);
            transition: all 0.3s;
        }

        .testimonial-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 15px 40px rgba(102,126,234,0.2);
        }

        .testimonial-text {
            font-style: italic;
            color: #555;
            margin-bottom: 1.5rem;
            line-height: 1.8;
        }

        .testimonial-author {
            font-weight: bold;
            color: #667eea;
            margin-bottom: 0.3rem;
        }

        .testimonial-role {
            color: #888;
            font-size: 0.9rem;
        }

        /* Contact Section */
        .contact {
            padding: 80px 5%;
            max-width: 800px;
            margin: 0 auto;
        }

        .contact-form {
            background: white;
            padding: 3rem;
            border-radius: 20px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.1);
            margin-top: 2rem;
        }

        .form-group {
            margin-bottom: 1.5rem;
        }

        .form-group label {
            display: block;
            margin-bottom: 0.5rem;
            font-weight: 600;
            color: #333;
        }

        .form-group input,
        .form-group select,
        .form-group textarea {
            width: 100%;
            padding: 1rem;
            border: 2px solid #e0e0e0;
            border-radius: 10px;
            font-size: 1rem;
            transition: all 0.3s;
        }

        .form-group input:focus,
        .form-group select:focus,
        .form-group textarea:focus {
            outline: none;
            border-color: #667eea;
            box-shadow: 0 0 0 3px rgba(102,126,234,0.1);
        }

        .form-group textarea {
            resize: vertical;
            min-height: 120px;
        }

        .success-message {
            background: #d4edda;
            color: #155724;
            padding: 1rem;
            border-radius: 10px;
            margin-bottom: 1rem;
            display: none;
            border: 1px solid #c3e6cb;
        }

        .error-message {
            background: #f8d7da;
            color: #721c24;
            padding: 1rem;
            border-radius: 10px;
            margin-bottom: 1rem;
            display: none;
            border: 1px solid #f5c6cb;
        }

        /* Footer */
        footer {
            background: #2d3748;
            color: white;
            padding: 3rem 5%;
            text-align: center;
        }

        .footer-content {
            max-width: 1200px;
            margin: 0 auto;
        }

        .footer-links {
            display: flex;
            justify-content: center;
            gap: 2rem;
            margin-bottom: 2rem;
            flex-wrap: wrap;
        }

        .footer-links a {
            color: white;
            text-decoration: none;
            transition: color 0.3s;
        }

        .footer-links a:hover {
            color: #667eea;
        }

        .social-links {
            display: flex;
            justify-content: center;
            gap: 1.5rem;
            margin-top: 2rem;
        }

        .social-links a {
            color: white;
            font-size: 1.5rem;
            transition: all 0.3s;
        }

        .social-links a:hover {
            color: #667eea;
            transform: translateY(-3px);
        }

        /* Animations */
        @keyframes fadeInUp {
            from {
                opacity: 0;
                transform: translateY(30px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        @keyframes countUp {
            from {
                opacity: 0;
                transform: scale(0.5);
            }
            to {
                opacity: 1;
                transform: scale(1);
            }
        }

        /* Responsive */
        @media (max-width: 768px) {
            .hero h1 {
                font-size: 2.5rem;
            }

            .hero p {
                font-size: 1.1rem;
            }

            .nav-links {
                display: none;
                flex-direction: column;
                position: absolute;
                top: 100%;
                left: 0;
                right: 0;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                padding: 1rem;
                gap: 0.5rem;
            }

            .nav-links.active {
                display: flex;
            }

            .menu-toggle {
                display: flex;
            }

            .cta-buttons {
                flex-direction: column;
                align-items: center;
            }

            .process-steps {
                flex-direction: column;
            }

            .location-grid {
                grid-template-columns: 1fr;
            }

            .services-grid {
                grid-template-columns: 1fr;
            }
        }
    </style>
</head>
<body>
    <!-- Header -->
    <header>
        <nav>
            <div class="logo">YGN Technologies</div>
            <div class="menu-toggle" onclick="toggleMenu()">
                <span></span>
                <span></span>
                <span></span>
            </div>
            <ul class="nav-links" id="navLinks">
                <li><a href="#home" onclick="closeMenu()">Home</a></li>
                <li><a href="#locations" onclick="closeMenu()">Locations</a></li>
                <li><a href="#services" onclick="closeMenu()">Services</a></li>
                <li><a href="#process" onclick="closeMenu()">How It Works</a></li>
                <li><a href="#testimonials" onclick="closeMenu()">Success Stories</a></li>
                <li><a href="#contact" onclick="closeMenu()">Contact</a></li>
            </ul>
        </nav>
    </header>

    <!-- Hero Section -->
    <section id="home" class="hero">
        <div class="hero-content">
            <h1>Transform Your Career in the USA</h1>
            <p>We help Indian professionals land their dream jobs, achieve promotions, and unlock better opportunities in America through expert training and technical support.</p>
            <div class="cta-buttons">
                <a href="#contact" class="btn btn-primary">Get Started Today</a>
                <a href="#services" class="btn btn-secondary">Explore Services</a>
            </div>
        </div>
    </section>

    <!-- Locations Section -->
    <section id="locations" class="locations">
        <h2 class="section-title">We Serve Indian Professionals Nationwide</h2>
        <p class="section-subtitle">Connecting talent from major Indian cities to US opportunities</p>
        <div class="location-grid">
            {% for location in locations %}
            <div class="location-card">
                <div class="location-icon">{{ location.icon }}</div>
                <h3>{{ location.name }}</h3>
                <p>{{ location.description }}</p>
            </div>
            {% endfor %}
        </div>
    </section>

    <!-- Services Section -->
    <section id="services" class="services">
        <h2 class="section-title" style="text-align: center;">What We Offer</h2>
        <p class="section-subtitle" style="text-align: center;">Comprehensive career acceleration services</p>
        <div class="services-grid">
            {% for service in services %}
            <div class="service-card">
                <div class="service-icon">{{ service.icon }}</div>
                <h3>{{ service.title }}</h3>
                <p>{{ service.description }}</p>
                <button class="learn-more" onclick="openModal('{{ service.id }}')">Learn More →</button>
            </div>
            {% endfor %}
        </div>
    </section>

    <!-- Service Modals -->
    <div id="modal-profile-building" class="modal">
        <div class="modal-content">
            <div class="modal-header">
                <span class="close" onclick="closeModal('profile-building')">&times;</span>
                <div class="modal-icon">📝</div>
                <h2>Profile Building</h2>
                <p style="opacity: 0.9; margin-top: 0.5rem;">We craft compelling resumes, LinkedIn profiles, and portfolios that showcase your skills and experience to US employers effectively.</p>
            </div>
            <div class="modal-body">
                <div class="process-timeline">
                    <div class="timeline-item">
                        <h3>Step 1: Initial Assessment</h3>
                        <p>We start with a comprehensive analysis of your current profile, including your resume, LinkedIn, and online presence.</p>
                        <div class="example-box">
                            <h4>What We Review:</h4>
                            <ul>
                                <li>Current resume format and content</li>
                                <li>LinkedIn profile completeness and optimization</li>
                                <li>GitHub portfolio (for technical roles)</li>
                                <li>Professional online presence</li>
                            </ul>
                        </div>
                    </div>

                    <div class="timeline-item">
                        <h3>Step 2: Resume Transformation</h3>
                        <p>We rewrite your resume using ATS-friendly formats and industry-specific keywords that US recruiters look for.</p>
                        <div class="example-box">
                            <h4>Example Transformation:</h4>
                            <ul>
                                <li><strong>Before:</strong> "Worked on Java projects"</li>
                                <li><strong>After:</strong> "Architected and deployed 5+ microservices using Java Spring Boot, reducing API response time by 40% and serving 1M+ daily users"</li>
                            </ul>
                        </div>
                        <div class="highlight-box">
                            <h4>🎯 Key Focus Areas:</h4>
                            <ul>
                                <li>Quantifiable achievements with metrics</li>
                                <li>Action verbs and impact statements</li>
                                <li>ATS optimization for automated screening</li>
                                <li>Tailored for US job market standards</li>
                            </ul>
                        </div>
                    </div>

                    <div class="timeline-item">
                        <h3>Step 3: LinkedIn Optimization</h3>
                        <p>We optimize every section of your LinkedIn profile to increase visibility and attract recruiters.</p>
                        <div class="example-box">
                            <h4>Optimization Includes:</h4>
                            <ul>
                                <li>SEO-optimized headline (e.g., "Senior Full-Stack Engineer | React • Node.js • AWS | Building Scalable Solutions")</li>
                                <li>Compelling summary that tells your story</li>
                                <li>Rich media additions (presentations, projects, certifications)</li>
                                <li>Strategic keyword placement for recruiter searches</li>
                                <li>Recommendations and endorsements strategy</li>
                            </ul>
                        </div>
                    </div>

                    <div class="timeline-item">
                        <h3>Step 4: Portfolio Development</h3>
                        <p>For technical roles, we help you create or enhance your portfolio to showcase your best work.</p>
                        <div class="example-box">
                            <h4>Portfolio Components:</h4>
                            <ul>
                                <li>GitHub profile optimization with pinned repositories</li>
                                <li>Personal website/blog (optional)</li>
                                <li>Project documentation with clear README files</li>
                                <li>Case studies demonstrating problem-solving skills</li>
                            </ul>
                        </div>
                    </div>

                    <div class="timeline-item">
                        <h3>Step 5: Final Review & Launch</h3>
                        <p>We conduct a final review and provide you with multiple versions of your materials for different job applications.</p>
                        <div class="highlight-box">
                            <h4>📦 What You Receive:</h4>
                            <ul>
                                <li>ATS-optimized resume (Word & PDF)</li>
                                <li>Fully optimized LinkedIn profile</li>
                                <li>Cover letter template</li>
                                <li>Portfolio review and recommendations</li>
                                <li>Personal branding guide</li>
                            </ul>
                        </div>
                    </div>
                </div>
                
                <div class="cta-box">
                    <h3>Ready to Get Started?</h3>
                    <p>Let's transform your career together. Book your free consultation today!</p>
                    <a href="#contact" class="btn" onclick="closeModal('profile-building')">Contact Us Now</a>
                </div>
            </div>
        </div>
    </div>

    <div id="modal-technical-training" class="modal">
        <div class="modal-content">
            <div class="modal-header">
                <span class="close" onclick="closeModal('technical-training')">&times;</span>
                <div class="modal-icon">🎓</div>
                <h2>Technical Training</h2>
                <p style="opacity: 0.9; margin-top: 0.5rem;">Upskill with cutting-edge technologies and methodologies through our expert-led training programs tailored for the US job market.</p>
            </div>
            <div class="modal-body">
                <div class="process-timeline">
                    <div class="timeline-item">
                        <h3>Step 1: Skill Gap Analysis</h3>
                        <p>We assess your current technical skills against market demands and identify areas for improvement.</p>
                        <div class="example-box">
                            <h4>Assessment Areas:</h4>
                            <ul>
                                <li>Current technology stack proficiency</li>
                                <li>Industry trends and in-demand skills</li>
                                <li>Role-specific requirements analysis</li>
                                <li>Career goals alignment</li>
                            </ul>
                        </div>
                    </div>

                    <div class="timeline-item">
                        <h3>Step 2: Customized Learning Path</h3>
                        <p>Based on your assessment, we create a personalized training curriculum.</p>
                        <div class="highlight-box">
                            <h4>🎯 Popular Training Tracks:</h4>
                            <ul>
                                <li><strong>Full-Stack Development:</strong> React, Node.js, MongoDB, AWS</li>
                                <li><strong>Cloud Engineering:</strong> AWS/Azure/GCP, Kubernetes, Docker</li>
                                <li><strong>Data Science/ML:</strong> Python, TensorFlow, PyTorch, SQL</li>
                                <li><strong>DevOps:</strong> CI/CD, Jenkins, Terraform, Ansible</li>
                                <li><strong>System Design:</strong> Scalability, Architecture patterns</li>
                            </ul>
                        </div>
                    </div>

                    <div class="timeline-item">
                        <h3>Step 3: Hands-On Training</h3>
                        <p>Interactive sessions with real-world projects and industry best practices.</p>
                        <div class="example-box">
                            <h4>Example Project: E-Commerce Microservices</h4>
                            <ul>
                                <li>Build user authentication service with JWT</li>
                                <li>Create product catalog with search functionality</li>
                                <li>Implement payment gateway integration</li>
                                <li>Deploy on AWS with auto-scaling</li>
                                <li>Set up monitoring with CloudWatch</li>
                            </ul>
                        </div>
                    </div>

                    <div class="timeline-item">
                        <h3>Step 4: Live Projects & Portfolio Building</h3>
                        <p>Work on real-world projects that you can showcase to employers.</p>
                        <div class="example-box">
                            <h4>Project Examples:</h4>
                            <ul>
                                <li>Social media analytics dashboard</li>
                                <li>Real-time chat application with WebSockets</li>
                                <li>Machine learning model for prediction</li>
                                <li>Serverless REST API with Lambda</li>
                            </ul>
                        </div>
                    </div>

                    <div class="timeline-item">
                        <h3>Step 5: Certification Preparation</h3>
                        <p>We help you prepare for industry-recognized certifications valued by US employers.</p>
                        <div class="highlight-box">
                            <h4>🏆 Certification Support:</h4>
                            <ul>
                                <li>AWS Certified Solutions Architect</li>
                                <li>Google Cloud Professional</li>
                                <li>Microsoft Azure Administrator</li>
                                <li>Certified Kubernetes Administrator (CKA)</li>
                                <li>And more based on your track</li>
                            </ul>
                        </div>
                    </div>
                </div>
                
                <div class="cta-box">
                    <h3>Ready to Get Started?</h3>
                    <p>Let's transform your career together. Book your free consultation today!</p>
                    <a href="#contact" class="btn" onclick="closeModal('technical-training')">Contact Us Now</a>
                </div>
            </div>
        </div>
    </div>

    <div id="modal-job-search" class="modal">
        <div class="modal-content">
            <div class="modal-header">
                <span class="close" onclick="closeModal('job-search')">&times;</span>
                <div class="modal-icon">🎯</div>
                <h2>Job Search Strategy</h2>
                <p style="opacity: 0.9; margin-top: 0.5rem;">Get personalized job search strategies, interview preparation, and networking guidance to land your target role faster.</p>
            </div>
            <div class="modal-body">
                <div class="process-timeline">
                    <div class="timeline-item">
                        <h3>Step 1: Target Company Research</h3>
                        <p>We help you identify and research companies that align with your goals and visa status.</p>
                        <div class="example-box">
                            <h4>Research Includes:</h4>
                            <ul>
                                <li>Companies with H1B sponsorship history</li>
                                <li>Growth-stage startups vs. established firms</li>
                                <li>Company culture and work-life balance</li>
                                <li>Salary ranges and compensation packages</li>
                                <li>Interview processes and difficulty levels</li>
                            </ul>
                        </div>
                    </div>

                    <div class="timeline-item">
                        <h3>Step 2: Application Strategy</h3>
                        <p>Smart application tactics to maximize your response rate.</p>
                        <div class="highlight-box">
                            <h4>💡 Proven Strategies:</h4>
                            <ul>
                                <li><strong>Referrals:</strong> Leverage your network and ours for employee referrals</li>
                                <li><strong>Direct Outreach:</strong> Connect with hiring managers on LinkedIn</li>
                                <li><strong>Timing:</strong> Apply within first 48 hours of job posting</li>
                                <li><strong>Customization:</strong> Tailor each application to the job description</li>
                                <li><strong>Follow-up:</strong> Strategic follow-up sequences</li>
                            </ul>
                        </div>
                    </div>

                    <div class="timeline-item">
                        <h3>Step 3: Networking Mastery</h3>
                        <p>Build meaningful connections that open doors to opportunities.</p>
                        <div class="example-box">
                            <h4>Example LinkedIn Message:</h4>
                            <p><em>"Hi [Name], I noticed we both have experience with React and microservices. I'm really impressed by [Company]'s work on [Project]. Would you be open to a brief chat about your experience there? I'd love to learn from your journey."</em></p>
                        </div>
                    </div>

                    <div class="timeline-item">
                        <h3>Step 4: Interview Preparation</h3>
                        <p>Comprehensive preparation for every stage of the interview process.</p>
                        <div class="highlight-box">
                            <h4>📚 Preparation Coverage:</h4>
                            <ul>
                                <li><strong>Technical Rounds:</strong> LeetCode, system design, coding challenges</li>
                                <li><strong>Behavioral Rounds:</strong> STAR method, leadership stories</li>
                                <li><strong>Cultural Fit:</strong> Company values alignment</li>
                                <li><strong>Salary Negotiation:</strong> Market research and tactics</li>
                            </ul>
                        </div>
                    </div>

                    <div class="timeline-item">
                        <h3>Step 5: Offer Evaluation & Negotiation</h3>
                        <p>Expert guidance on evaluating offers and negotiating the best package.</p>
                        <div class="example-box">
                            <h4>What We Help You Evaluate:</h4>
                            <ul>
                                <li>Base salary vs. market standards</li>
                                <li>Stock options and equity packages</li>
                                <li>Benefits (health, 401k, PTO)</li>
                                <li>Visa sponsorship terms</li>
                                <li>Negotiation scripts and counter-offer strategies</li>
                            </ul>
                        </div>
                    </div>
                </div>
                
                <div class="cta-box">
                    <h3>Ready to Get Started?</h3>
                    <p>Let's transform your career together. Book your free consultation today!</p>
                    <a href="#contact" class="btn" onclick="closeModal('job-search')">Contact Us Now</a>
                </div>
            </div>
        </div>
    </div>

    <div id="modal-career-counseling" class="modal">
        <div class="modal-content">
            <div class="modal-header">
                <span class="close" onclick="closeModal('career-counseling')">&times;</span>
                <div class="modal-icon">💡</div>
                <h2>Career Counseling</h2>
                <p style="opacity: 0.9; margin-top: 0.5rem;">One-on-one sessions with career experts to identify growth opportunities, plan your career trajectory, and achieve promotions.</p>
            </div>
            <div class="modal-body">
                <div class="process-timeline">
                    <div class="timeline-item">
                        <h3>Step 1: Career Assessment</h3>
                        <p>Deep dive into your career history, strengths, and aspirations.</p>
                        <div class="example-box">
                            <h4>Assessment Areas:</h4>
                            <ul>
                                <li>Current role satisfaction and challenges</li>
                                <li>Skills inventory and strengths analysis</li>
                                <li>Career interests and values alignment</li>
                                <li>Short-term and long-term goals</li>
                            </ul>
                        </div>
                    </div>

                    <div class="timeline-item">
                        <h3>Step 2: Career Path Planning</h3>
                        <p>Create a detailed roadmap for your career progression.</p>
                        <div class="highlight-box">
                            <h4>🗺️ Career Path Examples:</h4>
                            <ul>
                                <li><strong>Technical Track:</strong> Senior Engineer → Staff Engineer → Principal Engineer</li>
                                <li><strong>Management Track:</strong> Tech Lead → Engineering Manager → Director</li>
                                <li><strong>Specialist Track:</strong> Data Scientist → Senior DS → ML Architect</li>
                            </ul>
                        </div>
                    </div>

                    <div class="timeline-item">
                        <h3>Step 3: Promotion Strategy</h3>
                        <p>Actionable strategies to position yourself for promotion.</p>
                        <div class="example-box">
                            <h4>Promotion Tactics:</h4>
                            <ul>
                                <li>Building visibility with leadership</li>
                                <li>Taking on high-impact projects</li>
                                <li>Developing leadership and mentoring skills</li>
                                <li>Documentation of achievements and impact</li>
                            </ul>
                        </div>
                    </div>

                    <div class="timeline-item">
                        <h3>Step 4: Ongoing Mentorship</h3>
                        <p>Regular check-ins and guidance as you progress through your career journey.</p>
                        <div class="highlight-box">
                            <h4>📞 Continuous Support:</h4>
                            <ul>
                                <li>Monthly 1-on-1 coaching sessions</li>
                                <li>Career decision guidance</li>
                                <li>Navigating workplace challenges</li>
                                <li>Performance review preparation</li>
                            </ul>
                        </div>
                    </div>
                </div>
                
                <div class="cta-box">
                    <h3>Ready to Get Started?</h3>
                    <p>Let's transform your career together. Book your free consultation today!</p>
                    <a href="#contact" class="btn" onclick="closeModal('career-counseling')">Contact Us Now</a>
                </div>
            </div>
        </div>
    </div>

    <div id="modal-mock-interviews" class="modal">
        <div class="modal-content">
            <div class="modal-header">
                <span class="close" onclick="closeModal('mock-interviews')">&times;</span>
                <div class="modal-icon">🤝</div>
                <h2>Mock Interviews</h2>
                <p style="opacity: 0.9; margin-top: 0.5rem;">Practice with realistic interview simulations and receive detailed feedback to boost your confidence and performance.</p>
            </div>
            <div class="modal-body">
                <div class="process-timeline">
                    <div class="timeline-item">
                        <h3>Step 1: Interview Type Selection</h3>
                        <p>We customize mock interviews based on your target role and company.</p>
                        <div class="example-box">
                            <h4>Interview Types We Cover:</h4>
                            <ul>
                                <li><strong>Coding Interviews:</strong> LeetCode-style problems, live coding</li>
                                <li><strong>System Design:</strong> Scalability, architecture discussions</li>
                                <li><strong>Behavioral:</strong> STAR method, leadership scenarios</li>
                                <li><strong>Technical Deep Dive:</strong> Past projects and experiences</li>
                            </ul>
                        </div>
                    </div>

                    <div class="timeline-item">
                        <h3>Step 2: Realistic Simulation</h3>
                        <p>Experience interviews that mirror actual FAANG and tech company processes.</p>
                        <div class="highlight-box">
                            <h4>🎭 How We Simulate:</h4>
                            <ul>
                                <li>Company-specific interview formats (Google, Amazon, Microsoft, etc.)</li>
                                <li>Time-pressured environment</li>
                                <li>Real interview questions from recent candidates</li>
                                <li>Video call setup (just like remote interviews)</li>
                            </ul>
                        </div>
                    </div>

                    <div class="timeline-item">
                        <h3>Step 3: System Design Practice</h3>
                        <p>Learn to design scalable systems and articulate your thought process.</p>
                        <div class="example-box">
                            <h4>Example Design Problems:</h4>
                            <ul>
                                <li>Design Twitter/Facebook feed</li>
                                <li>Design URL shortener (like bit.ly)</li>
                                <li>Design ride-sharing system (like Uber)</li>
                                <li>Design video streaming service (like Netflix)</li>
                            </ul>
                        </div>
                    </div>

                    <div class="timeline-item">
                        <h3>Step 4: Detailed Feedback & Improvement Plan</h3>
                        <p>Receive comprehensive feedback and actionable improvement steps.</p>
                        <div class="highlight-box">
                            <h4>📊 Feedback Report Includes:</h4>
                            <ul>
                                <li>Communication clarity score</li>
                                <li>Technical accuracy assessment</li>
                                <li>Problem-solving approach evaluation</li>
                                <li>Areas of strength and improvement</li>
                                <li>Timeline to interview readiness</li>
                            </ul>
                        </div>
                    </div>
                </div>
                
                <div class="cta-box">
                    <h3>Ready to Get Started?</h3>
                    <p>Let's transform your career together. Book your free consultation today!</p>
                    <a href="#contact" class="btn" onclick="closeModal('mock-interviews')">Contact Us Now</a>
                </div>
            </div>
        </div>
    </div>

    <div id="modal-technical-support" class="modal">
        <div class="modal-content">
            <div class="modal-header">
                <span class="close" onclick="closeModal('technical-support')">&times;</span>
                <div class="modal-icon">🔧</div>
                <h2>Technical Support</h2>
                <p style="opacity: 0.9; margin-top: 0.5rem;">Ongoing technical support and mentorship to help you excel in your current role and prepare for advanced positions.</p>
            </div>
            <div class="modal-body">
                <div class="process-timeline">
                    <div class="timeline-item">
                        <h3>Step 1: Current Role Assessment</h3>
                        <p>Understanding your day-to-day challenges and technical environment.</p>
                        <div class="example-box">
                            <h4>What We Assess:</h4>
                            <ul>
                                <li>Current tech stack and tools</li>
                                <li>Team structure and dynamics</li>
                                <li>Project complexity and challenges</li>
                                <li>Performance expectations</li>
                            </ul>
                        </div>
                    </div>

                    <div class="timeline-item">
                        <h3>Step 2: Technical Mentorship</h3>
                        <p>One-on-one guidance from experienced engineers who've worked in top US tech companies.</p>
                        <div class="highlight-box">
                            <h4>👨‍💻 Mentorship Areas:</h4>
                            <ul>
                                <li>Code review and best practices</li>
                                <li>Architecture and design patterns</li>
                                <li>Debugging complex issues</li>
                                <li>Performance optimization techniques</li>
                                <li>Testing strategies</li>
                            </ul>
                        </div>
                    </div>

                    <div class="timeline-item">
                        <h3>Step 3: Project Support</h3>
                        <p>Get help with challenging projects and technical decisions.</p>
                        <div class="example-box">
                            <h4>Example Support Scenarios:</h4>
                            <ul>
                                <li><strong>Scenario 1:</strong> "I need to migrate our monolith to microservices" → We help you plan the migration strategy</li>
                                <li><strong>Scenario 2:</strong> "Our API response time is too slow" → We guide you through profiling and optimization</li>
                                <li><strong>Scenario 3:</strong> "I'm stuck on architecture design" → We help you design scalable solutions</li>
                            </ul>
                        </div>
                    </div>

                    <div class="timeline-item">
                        <h3>Step 4: 24/7 Support Channel</h3>
                        <p>Access to our technical support team whenever you need help.</p>
                        <div class="highlight-box">
                            <h4>📞 Support Channels:</h4>
                            <ul>
                                <li><strong>Slack/Discord:</strong> Quick questions and discussions</li>
                                <li><strong>Scheduled Calls:</strong> Deep-dive technical sessions</li>
                                <li><strong>Code Reviews:</strong> Async feedback on your code</li>
                                <li><strong>Community:</strong> Connect with other professionals</li>
                            </ul>
                        </div>
                    </div>
                </div>
                
                <div class="cta-box">
                    <h3>Ready to Get Started?</h3>
                    <p>Let's transform your career together. Book your free consultation today!</p>
                    <a href="#contact" class="btn" onclick="closeModal('technical-support')">Contact Us Now</a>
                </div>
            </div>
        </div>
    </div>

    <!-- Process Section -->
    <section id="process" class="process">
        <h2 class="section-title" style="text-align: center;">How It Works</h2>
        <p class="section-subtitle" style="text-align: center;">Your journey to success in 4 simple steps</p>
        <div class="process-steps">
            {% for step in process_steps %}
            <div class="step">
                <div class="step-number">{{ step.number }}</div>
                <h3>{{ step.title }}</h3>
                <p>{{ step.description }}</p>
            </div>
            {% endfor %}
        </div>
    </section>

    <!-- Stats Section -->
    <section class="stats">
        <h2 class="section-title" style="text-align: center;">Our Impact</h2>
        <div class="stats-grid">
            {% for stat in stats %}
            <div class="stat-item">
                <div class="stat-number">{{ stat.number }}</div>
                <div class="stat-label">{{ stat.label }}</div>
            </div>
            {% endfor %}
        </div>
    </section>

    <!-- Testimonials Section -->
    <section id="testimonials" class="testimonials">
        <h2 class="section-title">Success Stories</h2>
        <p class="section-subtitle">Hear from professionals who transformed their careers with us</p>
        <div class="testimonial-grid">
            {% for testimonial in testimonials %}
            <div class="testimonial-card">
                <p class="testimonial-text">"{{ testimonial.text }}"</p>
                <p class="testimonial-author">{{ testimonial.name }}</p>
                <p class="testimonial-role">{{ testimonial.role }}</p>
            </div>
            {% endfor %}
        </div>
    </section>

    <!-- Contact Section -->
    <section id="contact" class="contact">
        <h2 class="section-title" style="text-align: center;">Start Your Journey Today</h2>
        <p class="section-subtitle" style="text-align: center;">Fill out the form and we'll get back to you within 24 hours</p>
        <div class="contact-form">
            <div class="success-message" id="successMessage"></div>
            <div class="error-message" id="errorMessage"></div>
            <form id="contactForm">
                <div class="form-group">
                    <label for="name">Full Name *</label>
                    <input type="text" id="name" name="name" required>
                </div>
                <div class="form-group">
                    <label for="email">Email Address *</label>
                    <input type="email" id="email" name="email" required>
                </div>
                <div class="form-group">
                    <label for="phone">Phone Number *</label>
                    <input type="tel" id="phone" name="phone" required>
                </div>
                <div class="form-group">
                    <label for="location">Your Location in India *</label>
                    <select id="location" name="location" required>
                        <option value="">Select your city</option>
                        <option value="mumbai">Mumbai</option>
                        <option value="bangalore">Bangalore</option>
                        <option value="delhi">Delhi NCR</option>
                        <option value="hyderabad">Hyderabad</option>
                        <option value="pune">Pune</option>
                        <option value="chennai">Chennai</option>
                        <option value="kolkata">Kolkata</option>
                        <option value="ahmedabad">Ahmedabad</option>
                        <option value="jaipur">Jaipur</option>
                        <option value="surat">Surat</option>
                        <option value="other">Other</option>
                    </select>
                </div>
                <div class="form-group">
                    <label for="service">Service Interested In *</label>
                    <select id="service" name="service" required>
                        <option value="">Select a service</option>
                        <option value="profile">Profile Building</option>
                        <option value="training">Technical Training</option>
                        <option value="job-search">Job Search Strategy</option>
                        <option value="counseling">Career Counseling</option>
                        <option value="interviews">Mock Interviews</option>
                        <option value="technical-support">Technical Support</option>
                        <option value="all">Complete Package</option>
                    </select>
                </div>
                <div class="form-group">
                    <label for="experience">Years of Experience</label>
                    <select id="experience" name="experience">
                        <option value="">Select experience</option>
                        <option value="0-2">0-2 years</option>
                        <option value="2-5">2-5 years</option>
                        <option value="5-10">5-10 years</option>
                        <option value="10+">10+ years</option>
                    </select>
                </div>
                <div class="form-group">
                    <label for="message">Tell Us About Your Goals</label>
                    <textarea id="message" name="message" placeholder="What are you looking to achieve? What's your current situation?"></textarea>
                </div>
                <button type="submit" class="btn btn-primary" style="width: 100%;">Submit Application</button>
            </form>
        </div>
    </section>

    <!-- Footer -->
    <footer>
        <div class="footer-content">
            <div class="footer-links">
                <a href="#home">Home</a>
                <a href="#services">Services</a>
                <a href="#process">How It Works</a>
                <a href="#testimonials">Success Stories</a>
                <a href="#contact">Contact</a>
                <a href="/privacy">Privacy Policy</a>
                <a href="/terms">Terms of Service</a>
            </div>
            <div class="social-links">
                <a href="#" title="LinkedIn">💼</a>
                <a href="#" title="Facebook">📘</a>
                <a href="#" title="Twitter">🐦</a>
                <a href="#" title="Instagram">📷</a>
            </div>
            <p style="margin-top: 2rem;">&copy; {{ year }} YGN Technologies. All rights reserved.</p>
            <p style="margin-top: 0.5rem; opacity: 0.8;">Empowering Indian Professionals to Achieve US Career Success</p>
            <p style="margin-top: 1rem; font-size: 0.9rem; opacity: 0.7;">Made with ❤️ in India | Serving Professionals Worldwide</p>
        </div>
    </footer>

    <script>
        // Modal functions
        function openModal(serviceId) {
            document.getElementById('modal-' + serviceId).style.display = 'block';
            document.body.style.overflow = 'hidden';
        }

        function closeModal(serviceId) {
            document.getElementById('modal-' + serviceId).style.display = 'none';
            document.body.style.overflow = 'auto';
        }

        // Close modal when clicking outside
        window.onclick = function(event) {
            if (event.target.classList.contains('modal')) {
                event.target.style.display = 'none';
                document.body.style.overflow = 'auto';
            }
        }

        // Mobile menu toggle
        function toggleMenu() {
            const navLinks = document.getElementById('navLinks');
            navLinks.classList.toggle('active');
        }

        function closeMenu() {
            const navLinks = document.getElementById('navLinks');
            navLinks.classList.remove('active');
        }

        // Smooth scrolling
        document.querySelectorAll('a[href^="#"]').forEach(anchor => {
            anchor.addEventListener('click', function (e) {
                e.preventDefault();
                const target = document.querySelector(this.getAttribute('href'));
                if (target) {
                    target.scrollIntoView({
                        behavior: 'smooth',
                        block: 'start'
                    });
                }
            });
        });

        // Form submission handler
        document.getElementById('contactForm').addEventListener('submit', async function(e) {
            e.preventDefault();
            
            const submitButton = this.querySelector('button[type="submit"]');
            const originalText = submitButton.textContent;
            submitButton.textContent = 'Submitting...';
            submitButton.disabled = true;
            
            const formData = new FormData(this);
            const data = Object.fromEntries(formData);
            
            try {
                const response = await fetch('/submit', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify(data)
                });
                
                const result = await response.json();
                
                const successMsg = document.getElementById('successMessage');
                const errorMsg = document.getElementById('errorMessage');
                
                if (result.success) {
                    successMsg.textContent = result.message;
                    successMsg.style.display = 'block';
                    errorMsg.style.display = 'none';
                    this.reset();
                    
                    setTimeout(() => {
                        successMsg.style.display = 'none';
                    }, 8000);
                } else {
                    errorMsg.textContent = result.message;
                    errorMsg.style.display = 'block';
                    successMsg.style.display = 'none';
                }
            } catch (error) {
                const errorMsg = document.getElementById('errorMessage');
                errorMsg.textContent = 'An error occurred. Please try again or contact us directly.';
                errorMsg.style.display = 'block';
            } finally {
                submitButton.textContent = originalText;
                submitButton.disabled = false;
            }
        });

        // Animate stats on scroll
        const observerOptions = {
            threshold: 0.5,
            rootMargin: '0px'
        };

        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.style.animation = 'countUp 2s ease-out';
                }
            });
        }, observerOptions);

        document.querySelectorAll('.stat-item').forEach(stat => {
            observer.observe(stat);
        });

        // Add animation to cards on scroll
        const cardObserver = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.style.animation = 'fadeInUp 0.6s ease forwards';
                }
            });
        }, { threshold: 0.1 });

        document.querySelectorAll('.service-card, .testimonial-card, .location-card').forEach(card => {
            cardObserver.observe(card);
        });
    </script>
</body>
</html>
"""

# ==================== DATA SECTION ====================

# Locations Data
LOCATIONS = [
    {"icon": "🏙️", "name": "Mumbai", "description": "Maharashtra's financial hub"},
    {"icon": "🌆", "name": "Bangalore", "description": "India's Silicon Valley"},
    {"icon": "🏢", "name": "Delhi NCR", "description": "Capital region excellence"},
    {"icon": "💼", "name": "Hyderabad", "description": "Tech innovation center"},
    {"icon": "🌉", "name": "Pune", "description": "Education & IT powerhouse"},
    {"icon": "🏛️", "name": "Chennai", "description": "South India's gateway"},
    {"icon": "🌊", "name": "Kolkata", "description": "Eastern metropolis"},
    {"icon": "✨", "name": "All India", "description": "Remote support available"}
]

# Services Data with Detailed Content
SERVICES = [
    {
        "id": "profile-building",
        "icon": "📝",
        "title": "Profile Building",
        "description": "We craft compelling resumes, LinkedIn profiles, and portfolios that showcase your skills and experience to US employers effectively.",
        "detailed_content": """
            <div class="process-timeline">
                <div class="timeline-item">
                    <h3>Step 1: Initial Assessment</h3>
                    <p>We start with a comprehensive analysis of your current profile, including your resume, LinkedIn, and online presence.</p>
                    <div class="example-box">
                        <h4>What We Review:</h4>
                        <ul>
                            <li>Current resume format and content</li>
                            <li>LinkedIn profile completeness and optimization</li>
                            <li>GitHub portfolio (for technical roles)</li>
                            <li>Professional online presence</li>
                        </ul>
                    </div>
                </div>

                <div class="timeline-item">
                    <h3>Step 2: Resume Transformation</h3>
                    <p>We rewrite your resume using ATS-friendly formats and industry-specific keywords that US recruiters look for.</p>
                    <div class="example-box">
                        <h4>Example Transformation:</h4>
                        <ul>
                            <li><strong>Before:</strong> "Worked on Java projects"</li>
                            <li><strong>After:</strong> "Architected and deployed 5+ microservices using Java Spring Boot, reducing API response time by 40% and serving 1M+ daily users"</li>
                        </ul>
                    </div>
                    <div class="highlight-box">
                        <h4>🎯 Key Focus Areas:</h4>
                        <ul>
                            <li>Quantifiable achievements with metrics</li>
                            <li>Action verbs and impact statements</li>
                            <li>ATS optimization for automated screening</li>
                            <li>Tailored for US job market standards</li>
                        </ul>
                    </div>
                </div>

                <div class="timeline-item">
                    <h3>Step 3: LinkedIn Optimization</h3>
                    <p>We optimize every section of your LinkedIn profile to increase visibility and attract recruiters.</p>
                    <div class="example-box">
                        <h4>Optimization Includes:</h4>
                        <ul>
                            <li>SEO-optimized headline (e.g., "Senior Full-Stack Engineer | React • Node.js • AWS | Building Scalable Solutions")</li>
                            <li>Compelling summary that tells your story</li>
                            <li>Rich media additions (presentations, projects, certifications)</li>
                            <li>Strategic keyword placement for recruiter searches</li>
                            <li>Recommendations and endorsements strategy</li>
                        </ul>
                    </div>
                </div>

                <div class="timeline-item">
                    <h3>Step 4: Portfolio Development</h3>
                    <p>For technical roles, we help you create or enhance your portfolio to showcase your best work.</p>
                    <div class="example-box">
                        <h4>Portfolio Components:</h4>
                        <ul>
                            <li>GitHub profile optimization with pinned repositories</li>
                            <li>Personal website/blog (optional)</li>
                            <li>Project documentation with clear README files</li>
                            <li>Case studies demonstrating problem-solving skills</li>
                        </ul>
                    </div>
                </div>

                <div class="timeline-item">
                    <h3>Step 5: Final Review & Launch</h3>
                    <p>We conduct a final review and provide you with multiple versions of your materials for different job applications.</p>
                    <div class="highlight-box">
                        <h4>📦 What You Receive:</h4>
                        <ul>
                            <li>ATS-optimized resume (Word & PDF)</li>
                            <li>Fully optimized LinkedIn profile</li>
                            <li>Cover letter template</li>
                            <li>Portfolio review and recommendations</li>
                            <li>Personal branding guide</li>
                        </ul>
                    </div>
                </div>
            </div>
        """
    },
    {
        "id": "technical-training",
        "icon": "🎓",
        "title": "Technical Training",
        "description": "Upskill with cutting-edge technologies and methodologies through our expert-led training programs tailored for the US job market.",
        "detailed_content": """
            <div class="process-timeline">
                <div class="timeline-item">
                    <h3>Step 1: Skill Gap Analysis</h3>
                    <p>We assess your current technical skills against market demands and identify areas for improvement.</p>
                    <div class="example-box">
                        <h4>Assessment Areas:</h4>
                        <ul>
                            <li>Current technology stack proficiency</li>
                            <li>Industry trends and in-demand skills</li>
                            <li>Role-specific requirements analysis</li>
                            <li>Career goals alignment</li>
                        </ul>
                    </div>
                </div>

                <div class="timeline-item">
                    <h3>Step 2: Customized Learning Path</h3>
                    <p>Based on your assessment, we create a personalized training curriculum.</p>
                    <div class="highlight-box">
                        <h4>🎯 Popular Training Tracks:</h4>
                        <ul>
                            <li><strong>Full-Stack Development:</strong> React, Node.js, MongoDB, AWS</li>
                            <li><strong>Cloud Engineering:</strong> AWS/Azure/GCP, Kubernetes, Docker</li>
                            <li><strong>Data Science/ML:</strong> Python, TensorFlow, PyTorch, SQL</li>
                            <li><strong>DevOps:</strong> CI/CD, Jenkins, Terraform, Ansible</li>
                            <li><strong>System Design:</strong> Scalability, Architecture patterns</li>
                        </ul>
                    </div>
                </div>

                <div class="timeline-item">
                    <h3>Step 3: Hands-On Training</h3>
                    <p>Interactive sessions with real-world projects and industry best practices.</p>
                    <div class="example-box">
                        <h4>Example Project: E-Commerce Microservices</h4>
                        <ul>
                            <li>Build user authentication service with JWT</li>
                            <li>Create product catalog with search functionality</li>
                            <li>Implement payment gateway integration</li>
                            <li>Deploy on AWS with auto-scaling</li>
                            <li>Set up monitoring with CloudWatch</li>
                        </ul>
                    </div>
                </div>

                <div class="timeline-item">
                    <h3>Step 4: Live Projects & Portfolio Building</h3>
                    <p>Work on real-world projects that you can showcase to employers.</p>
                    <div class="example-box">
                        <h4>Project Examples:</h4>
                        <ul>
                            <li>Social media analytics dashboard</li>
                            <li>Real-time chat application with WebSockets</li>
                            <li>Machine learning model for prediction</li>
                            <li>Serverless REST API with Lambda</li>
                        </ul>
                    </div>
                </div>

                <div class="timeline-item">
                    <h3>Step 5: Certification Preparation</h3>
                    <p>We help you prepare for industry-recognized certifications valued by US employers.</p>
                    <div class="highlight-box">
                        <h4>🏆 Certification Support:</h4>
                        <ul>
                            <li>AWS Certified Solutions Architect</li>
                            <li>Google Cloud Professional</li>
                            <li>Microsoft Azure Administrator</li>
                            <li>Certified Kubernetes Administrator (CKA)</li>
                            <li>And more based on your track</li>
                        </ul>
                    </div>
                </div>
            </div>
        """
    },
    {
        "id": "job-search",
        "icon": "🎯",
        "title": "Job Search Strategy",
        "description": "Get personalized job search strategies, interview preparation, and networking guidance to land your target role faster.",
        "detailed_content": """
            <div class="process-timeline">
                <div class="timeline-item">
                    <h3>Step 1: Target Company Research</h3>
                    <p>We help you identify and research companies that align with your goals and visa status.</p>
                    <div class="example-box">
                        <h4>Research Includes:</h4>
                        <ul>
                            <li>Companies with H1B sponsorship history</li>
                            <li>Growth-stage startups vs. established firms</li>
                            <li>Company culture and work-life balance</li>
                            <li>Salary ranges and compensation packages</li>
                            <li>Interview processes and difficulty levels</li>
                        </ul>
                    </div>
                </div>

                <div class="timeline-item">
                    <h3>Step 2: Application Strategy</h3>
                    <p>Smart application tactics to maximize your response rate.</p>
                    <div class="highlight-box">
                        <h4>💡 Proven Strategies:</h4>
                        <ul>
                            <li><strong>Referrals:</strong> Leverage your network and ours for employee referrals</li>
                            <li><strong>Direct Outreach:</strong> Connect with hiring managers on LinkedIn</li>
                            <li><strong>Timing:</strong> Apply within first 48 hours of job posting</li>
                            <li><strong>Customization:</strong> Tailor each application to the job description</li>
                            <li><strong>Follow-up:</strong> Strategic follow-up sequences</li>
                        </ul>
                    </div>
                </div>

                <div class="timeline-item">
                    <h3>Step 3: Networking Mastery</h3>
                    <p>Build meaningful connections that open doors to opportunities.</p>
                    <div class="example-box">
                        <h4>Networking Techniques:</h4>
                        <ul>
                            <li>LinkedIn networking message templates</li>
                            <li>Informational interview strategies</li>
                            <li>Professional meetups and tech events</li>
                            <li>Building relationships with recruiters</li>
                            <li>Alumni network activation</li>
                        </ul>
                    </div>
                    <div class="example-box">
                        <h4>Example LinkedIn Message:</h4>
                        <p><em>"Hi [Name], I noticed we both have experience with React and microservices. I'm really impressed by [Company]'s work on [Project]. Would you be open to a brief chat about your experience there? I'd love to learn from your journey."</em></p>
                    </div>
                </div>

                <div class="timeline-item">
                    <h3>Step 4: Interview Preparation</h3>
                    <p>Comprehensive preparation for every stage of the interview process.</p>
                    <div class="highlight-box">
                        <h4>📚 Preparation Coverage:</h4>
                        <ul>
                            <li><strong>Technical Rounds:</strong> LeetCode, system design, coding challenges</li>
                            <li><strong>Behavioral Rounds:</strong> STAR method, leadership stories</li>
                            <li><strong>Cultural Fit:</strong> Company values alignment</li>
                            <li><strong>Salary Negotiation:</strong> Market research and tactics</li>
                        </ul>
                    </div>
                </div>

                <div class="timeline-item">
                    <h3>Step 5: Offer Evaluation & Negotiation</h3>
                    <p>Expert guidance on evaluating offers and negotiating the best package.</p>
                    <div class="example-box">
                        <h4>What We Help You Evaluate:</h4>
                        <ul>
                            <li>Base salary vs. market standards</li>
                            <li>Stock options and equity packages</li>
                            <li>Benefits (health, 401k, PTO)</li>
                            <li>Visa sponsorship terms</li>
                            <li>Career growth opportunities</li>
                            <li>Negotiation scripts and counter-offer strategies</li>
                        </ul>
                    </div>
                </div>
            </div>
        """
    },
    {
        "id": "career-counseling",
        "icon": "💡",
        "title": "Career Counseling",
        "description": "One-on-one sessions with career experts to identify growth opportunities, plan your career trajectory, and achieve promotions.",
        "detailed_content": """
            <div class="process-timeline">
                <div class="timeline-item">
                    <h3>Step 1: Career Assessment</h3>
                    <p>Deep dive into your career history, strengths, and aspirations.</p>
                    <div class="example-box">
                        <h4>Assessment Areas:</h4>
                        <ul>
                            <li>Current role satisfaction and challenges</li>
                            <li>Skills inventory and strengths analysis</li>
                            <li>Career interests and values alignment</li>
                            <li>Short-term and long-term goals</li>
                            <li>Work-life balance preferences</li>
                        </ul>
                    </div>
                </div>

                <div class="timeline-item">
                    <h3>Step 2: Career Path Planning</h3>
                    <p>Create a detailed roadmap for your career progression.</p>
                    <div class="highlight-box">
                        <h4>🗺️ Career Path Examples:</h4>
                        <ul>
                            <li><strong>Technical Track:</strong> Senior Engineer → Staff Engineer → Principal Engineer</li>
                            <li><strong>Management Track:</strong> Tech Lead → Engineering Manager → Director</li>
                            <li><strong>Specialist Track:</strong> Data Scientist → Senior DS → ML Architect</li>
                            <li><strong>Product Track:</strong> Product Analyst → Product Manager → Senior PM</li>
                        </ul>
                    </div>
                </div>

                <div class="timeline-item">
                    <h3>Step 3: Promotion Strategy</h3>
                    <p>Actionable strategies to position yourself for promotion in your current or next role.</p>
                    <div class="example-box">
                        <h4>Promotion Tactics:</h4>
                        <ul>
                            <li>Building visibility with leadership</li>
                            <li>Taking on high-impact projects</li>
                            <li>Developing leadership and mentoring skills</li>
                            <li>Documentation of achievements and impact</li>
                            <li>Strategic relationships and sponsorship</li>
                            <li>Timing your promotion conversations</li>
                        </ul>
                    </div>
                </div>

                <div class="timeline-item">
                    <h3>Step 4: Skills Development Plan</h3>
                    <p>Identify and acquire skills needed for your target role.</p>
                    <div class="example-box">
                        <h4>Example Plan for Tech Lead Role:</h4>
                        <ul>
                            <li><strong>Technical:</strong> System design, architecture patterns</li>
                            <li><strong>Leadership:</strong> Mentoring junior engineers, code reviews</li>
                            <li><strong>Communication:</strong> Technical writing, presentations</li>
                            <li><strong>Project Management:</strong> Planning, estimation, delivery</li>
                            <li><strong>Business Acumen:</strong> Understanding product and metrics</li>
                        </ul>
                    </div>
                </div>

                <div class="timeline-item">
                    <h3>Step 5: Ongoing Mentorship</h3>
                    <p>Regular check-ins and guidance as you progress through your career journey.</p>
                    <div class="highlight-box">
                        <h4>📞 Continuous Support:</h4>
                        <ul>
                            <li>Monthly 1-on-1 coaching sessions</li>
                            <li>Career decision guidance</li>
                            <li>Navigating workplace challenges</li>
                            <li>Performance review preparation</li>
                            <li>Job change timing and strategy</li>
                        </ul>
                    </div>
                </div>
            </div>
        """
    },
    {
        "id": "mock-interviews",
        "icon": "🤝",
        "title": "Mock Interviews",
        "description": "Practice with realistic interview simulations and receive detailed feedback to boost your confidence and performance.",
        "detailed_content": """
            <div class="process-timeline">
                <div class="timeline-item">
                    <h3>Step 1: Interview Type Selection</h3>
                    <p>We customize mock interviews based on your target role and company.</p>
                    <div class="example-box">
                        <h4>Interview Types We Cover:</h4>
                        <ul>
                            <li><strong>Coding Interviews:</strong> LeetCode-style problems, live coding</li>
                            <li><strong>System Design:</strong> Scalability, architecture discussions</li>
                            <li><strong>Behavioral:</strong> STAR method, leadership scenarios</li>
                            <li><strong>Technical Deep Dive:</strong> Past projects and experiences</li>
                            <li><strong>Case Studies:</strong> Product and business scenarios</li>
                        </ul>
                    </div>
                </div>

                <div class="timeline-item">
                    <h3>Step 2: Realistic Simulation</h3>
                    <p>Experience interviews that mirror actual FAANG and tech company processes.</p>
                    <div class="highlight-box">
                        <h4>🎭 How We Simulate:</h4>
                        <ul>
                            <li>Company-specific interview formats (Google, Amazon, Microsoft, etc.)</li>
                            <li>Time-pressured environment</li>
                            <li>Real interview questions from recent candidates</li>
                            <li>Video call setup (just like remote interviews)</li>
                            <li>Collaborative coding platforms (CoderPad, HackerRank)</li>
                        </ul>
                    </div>
                </div>

                <div class="timeline-item">
                    <h3>Step 3: Coding Interview Practice</h3>
                    <p>Master data structures, algorithms, and problem-solving techniques.</p>
                    <div class="example-box">
                        <h4>Example Coding Session:</h4>
                        <ul>
                            <li><strong>Problem:</strong> "Design a LRU Cache"</li>
                            <li><strong>Practice:</strong> Think aloud, write clean code, test edge cases</li>
                            <li><strong>Topics Covered:</strong> Arrays, Trees, Graphs, Dynamic Programming</li>
                            <li><strong>Difficulty Levels:</strong> Easy → Medium → Hard (LeetCode style)</li>
                        </ul>
                    </div>
                </div>

                <div class="timeline-item">
                    <h3>Step 4: System Design Practice</h3>
                    <p>Learn to design scalable systems and articulate your thought process.</p>
                    <div class="example-box">
                        <h4>Example Design Problems:</h4>
                        <ul>
                            <li>Design Twitter/Facebook feed</li>
                            <li>Design URL shortener (like bit.ly)</li>
                            <li>Design ride-sharing system (like Uber)</li>
                            <li>Design video streaming service (like Netflix)</li>
                            <li>Design distributed cache</li>
                        </ul>
                    </div>
                    <div class="highlight-box">
                        <h4>🏗️ What We Cover:</h4>
                        <ul>
                            <li>Requirements gathering and clarification</li>
                            <li>High-level architecture design</li>
                            <li>Database schema and data modeling</li>
                            <li>Scalability and performance optimization</li>
                            <li>Trade-offs and alternative approaches</li>
                        </ul>
                    </div>
                </div>

                <div class="timeline-item">
                    <h3>Step 5: Behavioral Interview Mastery</h3>
                    <p>Perfect your storytelling and demonstrate leadership qualities.</p>
                    <div class="example-box">
                        <h4>Common Behavioral Questions:</h4>
                        <ul>
                            <li>"Tell me about a time you faced a conflict with a team member"</li>
                            <li>"Describe your most challenging project"</li>
                            <li>"How do you prioritize when everything is important?"</li>
                            <li>"Tell me about a failure and what you learned"</li>
                            <li>"Why do you want to work here?"</li>
                        </ul>
                    </div>
                </div>

                <div class="timeline-item">
                    <h3>Step 6: Detailed Feedback & Improvement Plan</h3>
                    <p>Receive comprehensive feedback and actionable improvement steps.</p>
                    <div class="highlight-box">
                        <h4>📊 Feedback Report Includes:</h4>
                        <ul>
                            <li>Communication clarity score</li>
                            <li>Technical accuracy assessment</li>
                            <li>Problem-solving approach evaluation</li>
                            <li>Code quality and best practices</li>
                            <li>Areas of strength and improvement</li>
                            <li>Specific resources for practice</li>
                            <li>Timeline to interview readiness</li>
                        </ul>
                    </div>
                </div>
            </div>
        """
    },
    {
        "id": "technical-support",
        "icon": "🔧",
        "title": "Technical Support",
        "description": "Ongoing technical support and mentorship to help you excel in your current role and prepare for advanced positions.",
        "detailed_content": """
            <div class="process-timeline">
                <div class="timeline-item">
                    <h3>Step 1: Current Role Assessment</h3>
                    <p>Understanding your day-to-day challenges and technical environment.</p>
                    <div class="example-box">
                        <h4>What We Assess:</h4>
                        <ul>
                            <li>Current tech stack and tools</li>
                            <li>Team structure and dynamics</li>
                            <li>Project complexity and challenges</li>
                            <li>Performance expectations</li>
                            <li>Growth opportunities within your org</li>
                        </ul>
                    </div>
                </div>

                <div class="timeline-item">
                    <h3>Step 2: Technical Mentorship</h3>
                    <p>One-on-one guidance from experienced engineers who've worked in top US tech companies.</p>
                    <div class="highlight-box">
                        <h4>👨‍💻 Mentorship Areas:</h4>
                        <ul>
                            <li>Code review and best practices</li>
                            <li>Architecture and design patterns</li>
                            <li>Debugging complex issues</li>
                            <li>Performance optimization techniques</li>
                            <li>Testing strategies (unit, integration, E2E)</li>
                            <li>Security best practices</li>
                        </ul>
                    </div>
                </div>

                <div class="timeline-item">
                    <h3>Step 3: Project Support</h3>
                    <p>Get help with challenging projects and technical decisions.</p>
                    <div class="example-box">
                        <h4>Example Support Scenarios:</h4>
                        <ul>
                            <li><strong>Scenario 1:</strong> "I need to migrate our monolith to microservices"
                                <br>→ We help you plan the migration strategy, choose tools, and avoid pitfalls</li>
                            <li><strong>Scenario 2:</strong> "Our API response time is too slow"
                                <br>→ We guide you through profiling, identifying bottlenecks, and optimization</li>
                            <li><strong>Scenario 3:</strong> "I'm implementing a new feature and stuck on architecture"
                                <br>→ We help you design scalable, maintainable solutions</li>
                        </ul>
                    </div>
                </div>

                <div class="timeline-item">
                    <h3>Step 4: Technology Consulting</h3>
                    <p>Guidance on technology choices and staying current with industry trends.</p>
                    <div class="example-box">
                        <h4>Consulting Topics:</h4>
                        <ul>
                            <li>Choosing between competing technologies (React vs Vue, SQL vs NoSQL)</li>
                            <li>Cloud platform selection (AWS, Azure, GCP)</li>
                            <li>Build vs Buy decisions</li>
                            <li>Technical debt management</li>
                            <li>Staying updated with new tech trends</li>
                        </ul>
                    </div>
                </div>

                <div class="timeline-item">
                    <h3>Step 5: Career Growth Enablement</h3>
                    <p>Technical support aligned with your career advancement goals.</p>
                    <div class="highlight-box">
                        <h4>🚀 Growth Support:</h4>
                        <ul>
                            <li>Building technical leadership skills</li>
                            <li>Leading technical discussions and design reviews</li>
                            <li>Mentoring junior team members effectively</li>
                            <li>Contributing to technical blog posts and talks</li>
                            <li>Open source contribution guidance</li>
                            <li>Building technical influence in your organization</li>
                        </ul>
                    </div>
                </div>

                <div class="timeline-item">
                    <h3>Step 6: 24/7 Support Channel</h3>
                    <p>Access to our technical support team whenever you need help.</p>
                    <div class="example-box">
                        <h4>Support Channels:</h4>
                        <ul>
                            <li><strong>Slack/Discord:</strong> Quick questions and discussions</li>
                            <li><strong>Scheduled Calls:</strong> Deep-dive technical sessions</li>
                            <li><strong>Code Reviews:</strong> Async feedback on your code</li>
                            <li><strong>Resource Library:</strong> Curated learning materials</li>
                            <li><strong>Community:</strong> Connect with other professionals</li>
                        </ul>
                    </div>
                </div>
            </div>
        """
    }
]

# Process Steps Data
PROCESS_STEPS = [
    {
        "number": "1",
        "title": "Initial Consultation",
        "description": "We assess your background, goals, and current situation"
    },
    {
        "number": "2",
        "title": "Custom Plan",
        "description": "Receive a personalized roadmap tailored to your objectives"
    },
    {
        "number": "3",
        "title": "Skill Development",
        "description": "Engage in training, profile building, and interview prep"
    },
    {
        "number": "4",
        "title": "Land Your Dream Job",
        "description": "Achieve your career goals with ongoing support"
    }
]

# Statistics Data
STATS = [
    {"number": "500+", "label": "Candidates Placed"},
    {"number": "75%", "label": "Success Rate"},
    {"number": "50+", "label": "Partner Companies"},
    {"number": "4+", "label": "Years Experience"}
]

# Testimonials Data
TESTIMONIALS = [
    {
        "text": "YGN Technologies helped me land a Senior Software Engineer role at a Fortune 500 company. Their technical training and interview prep were outstanding!",
        "name": "Rajesh Kumar",
        "role": "Senior Software Engineer, California"
    },
    {
        "text": "From profile building to job placement, the entire process was smooth. I got promoted within 6 months of joining their program. Highly recommended!",
        "name": "Priya Sharma",
        "role": "Product Manager, New York"
    },
    {
        "text": "The mock interviews and career counseling gave me the confidence I needed. Now I'm working at my dream company in Seattle!",
        "name": "Amit Patel",
        "role": "Data Scientist, Seattle"
    },
    {
        "text": "YGN's support was invaluable during my job search. They helped me negotiate a 40% salary increase. Thank you team!",
        "name": "Sneha Reddy",
        "role": "DevOps Engineer, Texas"
    }
]

# ==================== FLASK ROUTES ====================

@app.route('/')
def home():
    """Render the main homepage"""
    return render_template_string(
        HTML_TEMPLATE,
        locations=LOCATIONS,
        services=SERVICES,
        process_steps=PROCESS_STEPS,
        stats=STATS,
        testimonials=TESTIMONIALS,
        year=datetime.now().year
    )

@app.route('/submit', methods=['POST'])
def submit_form():
    """Handle form submission and save to file"""
    try:
        data = request.get_json()

        # Validate required fields
        required_fields = ['name', 'email', 'phone', 'location', 'service']
        for field in required_fields:
            if not data.get(field):
                return jsonify({
                    'success': False,
                    'message': f'Please fill in the {field} field.'
                }), 400

        # Log to console
        print("\n" + "="*60)
        print("NEW FORM SUBMISSION")
        print("="*60)
        print(f"Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"Name: {data.get('name')}")
        print(f"Email: {data.get('email')}")
        print(f"Phone: {data.get('phone')}")
        print(f"Location: {data.get('location')}")
        print(f"Service: {data.get('service')}")
        print(f"Experience: {data.get('experience', 'Not specified')}")
        print(f"Message: {data.get('message', 'No message provided')}")
        print("="*60 + "\n")

        # Save to text file
        with open('submissions.txt', 'a', encoding='utf-8') as f:
            f.write(f"\n{'='*60}\n")
            f.write(f"Submission Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"{'='*60}\n")
            f.write(f"Name: {data.get('name')}\n")
            f.write(f"Email: {data.get('email')}\n")
            f.write(f"Phone: {data.get('phone')}\n")
            f.write(f"Location: {data.get('location')}\n")
            f.write(f"Service Interested: {data.get('service')}\n")
            f.write(f"Experience: {data.get('experience', 'Not specified')}\n")
            f.write(f"Message: {data.get('message', 'No message provided')}\n")
            f.write(f"{'-'*60}\n")

        # Save to JSON file for structured data
        submission_data = {
            'timestamp': datetime.now().isoformat(),
            'name': data.get('name'),
            'email': data.get('email'),
            'phone': data.get('phone'),
            'location': data.get('location'),
            'service': data.get('service'),
            'experience': data.get('experience', ''),
            'message': data.get('message', '')
        }

        # Read existing submissions or create new list
        submissions_file = 'submissions.json'
        if os.path.exists(submissions_file):
            with open(submissions_file, 'r', encoding='utf-8') as f:
                submissions = json.load(f)
        else:
            submissions = []

        submissions.append(submission_data)

        # Write back to file
        with open(submissions_file, 'w', encoding='utf-8') as f:
            json.dump(submissions, f, indent=2, ensure_ascii=False)

        return jsonify({
            'success': True,
            'message': f'Thank you {data.get("name")}! We have received your application and will contact you within 24 hours at {data.get("email")}. Check your inbox (and spam folder) for our email!'
        })

    except Exception as e:
        print(f"Error processing form: {str(e)}")
        return jsonify({
            'success': False,
            'message': f'An error occurred while processing your request. Please try again or contact us directly.'
        }), 500

@app.route('/api/stats')
def get_stats():
    """API endpoint to get statistics"""
    return jsonify({
        'success': True,
        'data': STATS
    })

@app.route('/api/locations')
def get_locations():
    """API endpoint to get locations"""
    return jsonify({
        'success': True,
        'data': LOCATIONS
    })

@app.route('/api/services')
def get_services():
    """API endpoint to get services"""
    return jsonify({
        'success': True,
        'data': SERVICES
    })

@app.route('/api/testimonials')
def get_testimonials():
    """API endpoint to get testimonials"""
    return jsonify({
        'success': True,
        'data': TESTIMONIALS
    })

@app.route('/api/submissions')
def get_submissions():
    """API endpoint to view all submissions (for admin use)"""
    try:
        submissions_file = 'submissions.json'
        if os.path.exists(submissions_file):
            with open(submissions_file, 'r', encoding='utf-8') as f:
                submissions = json.load(f)
            return jsonify({
                'success': True,
                'count': len(submissions),
                'data': submissions
            })
        else:
            return jsonify({
                'success': True,
                'count': 0,
                'data': [],
                'message': 'No submissions yet'
            })
    except Exception as e:
        return jsonify({
            'success': False,
            'message': str(e)
        }), 500

@app.route('/privacy')
def privacy():
    """Privacy Policy page"""
    privacy_html = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Privacy Policy - YGN Technologies</title>
        <style>
            body { font-family: Arial, sans-serif; max-width: 800px; margin: 50px auto; padding: 20px; line-height: 1.6; }
            h1 { color: #667eea; }
            h2 { color: #764ba2; margin-top: 30px; }
            a { color: #667eea; text-decoration: none; }
            a:hover { text-decoration: underline; }
        </style>
    </head>
    <body>
        <h1>Privacy Policy</h1>
        <p><strong>Effective Date:</strong> """ + datetime.now().strftime('%B %d, %Y') + """</p>
        
        <h2>1. Information We Collect</h2>
        <p>We collect information you provide directly to us, including name, email, phone number, location, and career-related information when you submit forms on our website.</p>
        
        <h2>2. How We Use Your Information</h2>
        <p>We use the information we collect to:</p>
        <ul>
            <li>Provide career services and support</li>
            <li>Communicate with you about our services</li>
            <li>Improve our website and services</li>
            <li>Send you relevant updates and opportunities</li>
        </ul>
        
        <h2>3. Information Sharing</h2>
        <p>We do not sell or rent your personal information to third parties. We may share your information only with your consent or as required by law.</p>
        
        <h2>4. Data Security</h2>
        <p>We implement appropriate security measures to protect your personal information from unauthorized access, alteration, or disclosure.</p>
        
        <h2>5. Contact Us</h2>
        <p>If you have questions about this Privacy Policy, please contact us through our website.</p>
        
        <p><a href="/">← Back to Home</a></p>
    </body>
    </html>
    """
    return privacy_html

@app.route('/terms')
def terms():
    """Terms of Service page"""
    terms_html = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Terms of Service - YGN Technologies</title>
        <style>
            body { font-family: Arial, sans-serif; max-width: 800px; margin: 50px auto; padding: 20px; line-height: 1.6; }
            h1 { color: #667eea; }
            h2 { color: #764ba2; margin-top: 30px; }
            a { color: #667eea; text-decoration: none; }
            a:hover { text-decoration: underline; }
        </style>
    </head>
    <body>
        <h1>Terms of Service</h1>
        <p><strong>Effective Date:</strong> """ + datetime.now().strftime('%B %d, %Y') + """</p>
        
        <h2>1. Acceptance of Terms</h2>
        <p>By accessing and using YGN Technologies' services, you accept and agree to be bound by these Terms of Service.</p>
        
        <h2>2. Services Description</h2>
        <p>YGN Technologies provides career development services including profile building, technical training, job search strategy, and career counseling for professionals seeking opportunities in the USA.</p>
        
        <h2>3. User Responsibilities</h2>
        <p>You agree to:</p>
        <ul>
            <li>Provide accurate and complete information</li>
            <li>Maintain the confidentiality of your account information</li>
            <li>Use our services in compliance with all applicable laws</li>
            <li>Not misuse or attempt to gain unauthorized access to our systems</li>
        </ul>
        
        <h2>4. Service Limitations</h2>
        <p>While we strive to help you achieve your career goals, we cannot guarantee job placement, promotions, or specific salary outcomes.</p>
        
        <h2>5. Intellectual Property</h2>
        <p>All content on this website, including text, graphics, logos, and software, is the property of YGN Technologies and protected by copyright laws.</p>
        
        <h2>6. Limitation of Liability</h2>
        <p>YGN Technologies shall not be liable for any indirect, incidental, special, or consequential damages arising from the use of our services.</p>
        
        <h2>7. Changes to Terms</h2>
        <p>We reserve the right to modify these terms at any time. Continued use of our services constitutes acceptance of updated terms.</p>
        
        <h2>8. Contact</h2>
        <p>For questions about these Terms of Service, please contact us through our website.</p>
        
        <p><a href="/">← Back to Home</a></p>
    </body>
    </html>
    """
    return terms_html

@app.errorhandler(404)
def not_found(e):
    """Handle 404 errors"""
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>404 - Page Not Found</title>
        <style>
            body { 
                font-family: Arial, sans-serif; 
                text-align: center; 
                padding: 100px;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
            }
            h1 { font-size: 4rem; margin-bottom: 1rem; }
            p { font-size: 1.5rem; margin-bottom: 2rem; }
            a { 
                color: white; 
                text-decoration: none; 
                padding: 1rem 2rem;
                border: 2px solid white;
                border-radius: 50px;
                transition: all 0.3s;
                display: inline-block;
            }
            a:hover {
                background: white;
                color: #667eea;
            }
        </style>
    </head>
    <body>
        <h1>404</h1>
        <p>Oops! The page you're looking for doesn't exist.</p>
        <a href="/">Go Back Home</a>
    </body>
    </html>
    """, 404

@app.errorhandler(500)
def internal_error(e):
    """Handle 500 errors"""
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>500 - Server Error</title>
        <style>
            body { 
                font-family: Arial, sans-serif; 
                text-align: center; 
                padding: 100px;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
            }
            h1 { font-size: 4rem; margin-bottom: 1rem; }
            p { font-size: 1.5rem; margin-bottom: 2rem; }
            a { 
                color: white; 
                text-decoration: none; 
                padding: 1rem 2rem;
                border: 2px solid white;
                border-radius: 50px;
                transition: all 0.3s;
                display: inline-block;
            }
            a:hover {
                background: white;
                color: #667eea;
            }
        </style>
    </head>
    <body>
        <h1>500</h1>
        <p>Something went wrong on our end. Please try again later.</p>
        <a href="/">Go Back Home</a>
    </body>
    </html>
    """, 500

# ==================== MAIN EXECUTION ====================

if __name__ == '__main__':
    print("\n" + "="*70)
    print(" "*15 + "YGN TECHNOLOGIES WEBSITE")
    print("="*70)
    print("\n🚀 Starting Flask Application...")
    print("\n📍 Access the website at: http://localhost:5000")
    print("📍 Or from other devices: http://YOUR_LOCAL_IP:5000")
    print("\n📊 API Endpoints Available:")
    print("   • http://localhost:5000/api/stats")
    print("   • http://localhost:5000/api/locations")
    print("   • http://localhost:5000/api/services")
    print("   • http://localhost:5000/api/testimonials")
    print("   • http://localhost:5000/api/submissions (view all submissions)")
    print("\n📝 Form submissions will be saved to:")
    print("   • submissions.txt (human-readable)")
    print("   • submissions.json (structured data)")
    print("\n⚠️  Press CTRL+C to stop the server")
    print("="*70 + "\n")

    # Run the Flask app
    # debug=True enables auto-reload and detailed error messages
    # host='0.0.0.0' allows access from other devices on your network
    # port=5000 is the default Flask port
    app.run(debug=True, host='0.0.0.0', port=5000)