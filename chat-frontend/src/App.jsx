import { useState } from "react";
import "./App.css";
import Chatbot from "./Chatbot";
import profilePhoto from "./assets/profile.jpg"; // place your photo in src/assets/profile.jpg

function App() {
  const [showChat, setShowChat] = useState(false);

  return (
    <div className="portfolio-container">
      {/* ---------- HERO SECTION ---------- */}
      <section className="hero-section">
        <img src={profilePhoto} alt="Karthik Shetty" className="profile-photo" />
        <div className="hero-text">
          <h1 className="title">Karthik Shetty</h1>
          <p className="subtitle">Software Engineer | Developer | Automation Enthusiast</p>
          <p className="description">
            Passionate about building intelligent systems and automating workflows.  
            Experienced in Python, Java, RAG, Docker, and Kafka, React, integration of AI Agents to other models or using RAG, workflow design using n8n.  
          </p>
        </div>
      </section>

      {/* ---------- ABOUT SECTION ---------- */}
      <section className="about-section">
        <h2>About Me</h2>
        <p>
          I'm a software engineer who loves creating efficient and scalable backend systems,
          integrating automation pipelines, and exploring AI-based solutions.  
          I enjoy solving problems and continuously learning new technologies to grow as a full-stack developer.
        </p>
      </section>

      {/* ---------- SKILLS SECTION ---------- */}
      <section className="skills-section">
        <h2>Skills</h2>
        <div className="skills-grid">
          <div className="skill-card">Python</div>
          <div className="skill-card">Flask</div>
          <div className="skill-card">Generative AI</div>
          <div className="skill-card">RAG</div>
          <div className="skill-card">Prompting</div>
          <div className="skill-card">Multithreading</div>
          <div className="skill-card">Machine Learning</div>
          <div className="skill-card">Java</div>
          <div className="skill-card">REST API</div>
          <div className="skill-card">MVC Model</div>
          <div className="skill-card">React</div>
          <div className="skill-card">Docker</div>
          <div className="skill-card">Kafka</div>
          <div className="skill-card">AWS</div>
          <div className="skill-card">GCP</div>
          <div className="skill-card">ECS</div>
          <div className="skill-card">Amazon Bedrock</div>
          <div className="skill-card">Networking</div>
          <div className="skill-card">DSA</div>
          <div className="skill-card">Unit Testing</div>
        </div>
      </section>

      {/* ---------- PROJECTS SECTION ---------- */}
      <section className="projects-section">
        <h2>Projects</h2>
        <div className="projects-grid">
          <div className="project-card">
            <h3>TextSnap OCR</h3>
            <p>
              A Spring Boot app that extracts text from images using Tess4J and converts it to
              DOCX or PDF files.
              
            </p>
            <a href="https://github.com/karthik/textsnap" target="_blank" rel="noopener noreferrer">View Project</a>
          </div>
          <div className="project-card">
            <h3>Kafka Log Explorer</h3>
            <p>
              A PyQt-based desktop app with AI integration for analyzing Kafka log streams in real time.
            </p>
            <a href="https://github.com/karthik/kafka-log-explorer" target="_blank" rel="noopener noreferrer">View Project</a>
          </div>
          <div className="project-card">
            <h3>SOAP API Test Framework</h3>
            <p>
              Automated testing framework for SOAP services using Python’s Zeep and unittest.
            </p>
            <a href="https://github.com/karthik/soap-framework" target="_blank" rel="noopener noreferrer">View Project</a>
          </div>
        </div>
      </section>

      {/* ---------- CONTACT SECTION ---------- */}
      <section className="contact-section">
        <h2>Contact</h2>
        <p>Email: <a href="mailto:Karthikakala13@gmail.com">karthikakala13@gmail.com</a></p>
        <p>Phone: <a href="tel:+919071846592">+91 9071846592</a></p>
        <p>
          <a href="https://github.com/kart9071" target="_blank" rel="noopener noreferrer">GitHub</a> |
          <a href="https://www.linkedin.com/in/karthik-shetty-b4794b230/" target="_blank" rel="noopener noreferrer"> LinkedIn</a>
        </p>
      </section>

      {/* ---------- CHATBOT BUTTON ---------- */}
      <button
        className="chat-toggle-btn"
        onClick={() => setShowChat((prev) => !prev)}
      >
        {showChat ? "Close Chat" : "💬 Chat with AI"}
      </button>

      {/* ---------- CHAT INTERFACE ---------- */}
      {showChat && <Chatbot />}
    </div>
  );
}

export default App;
