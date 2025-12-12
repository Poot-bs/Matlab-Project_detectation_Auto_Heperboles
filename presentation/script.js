const slides = [
    {
        title: "Détection et Interpolation Automatisée d'Hyperboles",
        subtitle: "Vision par Ordinateur & Calcul Numérique",
        type: "title",
        gradient: "gradient-title"
    },
    {
        title: "Objectifs du Projet",
        type: "content",
        gradient: "gradient-content",
        items: [
            { icon: "🎯", text: "Détecter automatiquement des hyperboles dans des images" },
            { icon: "📐", text: "Reconstruire et lisser les courbes via interpolation mathématique" },
            { icon: "📊", text: "Évaluer quantitativement la qualité (EMR)" },
            { icon: "📈", text: "Générer des rapports structurés (CSV, JSON)" }
        ]
    },
    {
        title: "Stack Technique",
        type: "tech",
        gradient: "gradient-tech",
        techs: [
            { name: "OpenCV", desc: "Traitement d'images, détection de contours", color: "red" },
            { name: "NumPy", desc: "Algèbre linéaire, manipulation matricielle", color: "blue" },
            { name: "SciPy", desc: "SVD, optimisation, splines cubiques", color: "green" },
            { name: "Pandas", desc: "Structuration des résultats, export CSV", color: "purple" },
            { name: "Matplotlib", desc: "Visualisation et graphiques comparatifs", color: "orange" }
        ]
    },
    {
        title: "Architecture Logicielle",
        type: "architecture",
        gradient: "gradient-architecture",
        modules: [
            { name: "detection/", desc: "Analyse d'image et fitting géométrique" },
            { name: "interpolation/", desc: "Algorithmes de reconstruction" },
            { name: "evaluation/", desc: "Calcul des métriques EMR" },
            { name: "utils/", desc: "I/O et visualisation" },
            { name: "main.py", desc: "Orchestrateur principal" }
        ]
    },
    {
        title: "Méthodologie: Détection",
        type: "methodology",
        gradient: "gradient-methodology",
        steps: [
            { num: "1", title: "Prétraitement", desc: "Conversion gris + Flou Gaussien" },
            { num: "2", title: "Extraction", desc: "Filtre de Canny pour les bords" },
            { num: "3", title: "Filtrage", desc: "Sélection des contours significatifs" },
            { num: "4", title: "Conic Fitting", desc: "SVD pour Ax²+Bxy+Cy²+Dx+Ey+F=0" }
        ]
    },
    {
        title: "Classification des Coniques",
        type: "math",
        gradient: "gradient-math",
        formula: "Δ = B² - 4AC > 0",
        explanation: "Pour qu'une conique soit une hyperbole, son discriminant doit être strictement positif"
    },
    {
        title: "Méthodes d'Interpolation",
        type: "interpolation",
        gradient: "gradient-interpolation",
        methods: [
            { 
                name: "Linéaire", 
                icon: "📏",
                desc: "Segments de droite",
                pros: "Simple et rapide",
                cons: "Non dérivable aux jonctions"
            },
            { 
                name: "Polynomiale", 
                icon: "📐",
                desc: "Polynôme degré 3",
                pros: "Lisse globalement",
                cons: "Phénomène de Runge possible"
            },
            { 
                name: "Spline Cubique", 
                icon: "✨",
                desc: "Polynômes par morceaux",
                pros: "Continuité C², très précise",
                cons: "Plus coûteuse en calcul"
            }
        ]
    },
    {
        title: "Évaluation: EMR",
        type: "evaluation",
        gradient: "gradient-evaluation",
        content: {
            formula: "EMR = (1/N) Σ |y_pred - y_true| / |y_true|",
            protocol: [
                "Séparation: points pairs (entraînement) / impairs (test)",
                "Construction du modèle sur l'entraînement",
                "Mesure de l'erreur sur les données test"
            ]
        }
    },
    {
        title: "Résultats & Livrables",
        type: "results",
        gradient: "gradient-results",
        deliverables: [
            { icon: "🖼️", name: "Images Annotées", desc: "Hyperboles superposées" },
            { icon: "📊", name: "Graphiques", desc: "Comparaison des interpolations" },
            { icon: "📄", name: "detection_summary.csv", desc: "Nombre d'hyperboles/image" },
            { icon: "📉", name: "emr_results.csv", desc: "Erreur par méthode" },
            { icon: "📈", name: "average_emr.csv", desc: "Performance globale" }
        ]
    },
    {
        title: "Conclusion & Perspectives",
        type: "conclusion",
        gradient: "gradient-conclusion",
        strengths: [
            "✓ Automatisation totale du pipeline",
            "✓ Robustesse mathématique (SVD)",
            "✓ Architecture modulaire et extensible"
        ],
        future: [
            "→ Deep Learning (YOLO/CNN)",
            "→ Amélioration en environnements bruités",
            "→ Temps réel"
        ]
    }
];

let currentSlide = 0;
let direction = 'forward';

function renderSlide(slide, animationClass) {
    const container = document.getElementById('slide-content');
    container.className = `slide-content ${slide.gradient} ${animationClass}`;
    
    let html = '';
    
    switch(slide.type) {
        case 'title':
            html = `
                <div class="title-slide fade-in">
                    <h1>${slide.title}</h1>
                    <p class="subtitle">${slide.subtitle}</p>
                    <div class="date">Décembre 2025</div>
                </div>
            `;
            break;
            
        case 'content':
            html = `
                <div class="content-slide">
                    <h2>${slide.title}</h2>
                    <div class="content-items">
                        ${slide.items.map(item => `
                            <div class="content-item">
                                <span class="icon">${item.icon}</span>
                                <p>${item.text}</p>
                            </div>
                        `).join('')}
                    </div>
                </div>
            `;
            break;
            
        case 'tech':
            html = `
                <div class="tech-slide">
                    <h2>${slide.title}</h2>
                    <div class="tech-grid">
                        ${slide.techs.map(tech => `
                            <div class="tech-card">
                                <div class="tech-icon ${tech.color}">${tech.name[0]}</div>
                                <h3>${tech.name}</h3>
                                <p>${tech.desc}</p>
                            </div>
                        `).join('')}
                    </div>
                </div>
            `;
            break;
            
        case 'architecture':
            html = `
                <div class="architecture-slide">
                    <h2>${slide.title}</h2>
                    <div class="modules">
                        ${slide.modules.map(module => `
                            <div class="module-item">
                                <span class="module-name">${module.name}</span>
                                <p>${module.desc}</p>
                            </div>
                        `).join('')}
                    </div>
                </div>
            `;
            break;
            
        case 'methodology':
            html = `
                <div class="methodology-slide">
                    <h2>${slide.title}</h2>
                    <div class="steps-grid">
                        ${slide.steps.map(step => `
                            <div class="step-card">
                                <span class="bg-num">${step.num}</span>
                                <div class="num">${step.num}</div>
                                <h3>${step.title}</h3>
                                <p>${step.desc}</p>
                            </div>
                        `).join('')}
                    </div>
                </div>
            `;
            break;
            
        case 'math':
            html = `
                <div class="math-slide">
                    <h2>${slide.title}</h2>
                    <div class="formula-box">
                        <div class="formula">${slide.formula}</div>
                        <p>${slide.explanation}</p>
                    </div>
                </div>
            `;
            break;
            
        case 'interpolation':
            html = `
                <div class="interpolation-slide">
                    <h2>${slide.title}</h2>
                    <div class="methods-grid">
                        ${slide.methods.map(method => `
                            <div class="method-card">
                                <div class="method-icon">${method.icon}</div>
                                <h3>${method.name}</h3>
                                <p class="desc">${method.desc}</p>
                                <div class="pros">✓ ${method.pros}</div>
                                <div class="cons">✗ ${method.cons}</div>
                            </div>
                        `).join('')}
                    </div>
                </div>
            `;
            break;
            
        case 'evaluation':
            html = `
                <div class="evaluation-slide">
                    <h2>${slide.title}</h2>
                    <div class="emr-formula">
                        <div class="formula">${slide.content.formula}</div>
                    </div>
                    <div class="protocol">
                        ${slide.content.protocol.map((item, idx) => `
                            <div class="protocol-item">
                                <span class="protocol-num">${idx + 1}</span>
                                <p>${item}</p>
                            </div>
                        `).join('')}
                    </div>
                </div>
            `;
            break;
            
        case 'results':
            html = `
                <div class="results-slide">
                    <h2>${slide.title}</h2>
                    <div class="deliverables">
                        ${slide.deliverables.map(item => `
                            <div class="deliverable-item">
                                <span class="deliverable-icon">${item.icon}</span>
                                <div>
                                    <h3>${item.name}</h3>
                                    <p>${item.desc}</p>
                                </div>
                            </div>
                        `).join('')}
                    </div>
                </div>
            `;
            break;
            
        case 'conclusion':
            html = `
                <div class="conclusion-slide">
                    <h2>${slide.title}</h2>
                    <div class="conclusion-grid">
                        <div class="conclusion-box">
                            <h3>Points Forts</h3>
                            ${slide.strengths.map(item => `<p>${item}</p>`).join('')}
                        </div>
                        <div class="conclusion-box">
                            <h3>Perspectives</h3>
                            ${slide.future.map(item => `<p>${item}</p>`).join('')}
                        </div>
                    </div>
                </div>
            `;
            break;
    }
    
    container.innerHTML = html;
}

function updateIndicators() {
    const indicatorsContainer = document.getElementById('indicators');
    indicatorsContainer.innerHTML = slides.map((_, idx) => `
        <button class="indicator ${idx === currentSlide ? 'active' : ''}" onclick="goToSlide(${idx})"></button>
    `).join('');
}

function updateCounter() {
    document.getElementById('counter').textContent = `${currentSlide + 1} / ${slides.length}`;
}

function nextSlide() {
    direction = 'forward';
    currentSlide = (currentSlide + 1) % slides.length;
    renderSlide(slides[currentSlide], 'slide-in-right');
    updateIndicators();
    updateCounter();
}

function prevSlide() {
    direction = 'backward';
    currentSlide = (currentSlide - 1 + slides.length) % slides.length;
    renderSlide(slides[currentSlide], 'slide-in-left');
    updateIndicators();
    updateCounter();
}

function goToSlide(index) {
    direction = index > currentSlide ? 'forward' : 'backward';
    currentSlide = index;
    renderSlide(slides[currentSlide], direction === 'forward' ? 'slide-in-right' : 'slide-in-left');
    updateIndicators();
    updateCounter();
}

// Keyboard navigation
document.addEventListener('keydown', (e) => {
    if (e.key === 'ArrowRight') nextSlide();
    if (e.key === 'ArrowLeft') prevSlide();
});

// Initialize
renderSlide(slides[0], 'fade-in');
updateIndicators();
updateCounter();
