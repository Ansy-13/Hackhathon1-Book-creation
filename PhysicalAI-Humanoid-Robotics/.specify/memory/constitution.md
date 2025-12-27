<!-- SYNC IMPACT REPORT
Version change: 0.1.0 → 1.0.0
Modified principles: [PRINCIPLE_1_NAME] → Accuracy and Verification, [PRINCIPLE_2_NAME] → Academic Writing Standards, [PRINCIPLE_3_NAME] → Reproducibility Requirements, [PRINCIPLE_4_NAME] → Research Rigor Standards, [PRINCIPLE_5_NAME] → Citation and Plagiarism Policy, [PRINCIPLE_6_NAME] → Content Quality Standards
Added sections: None
Removed sections: None
Templates requiring updates: ⚠ pending - .specify/templates/plan-template.md, .specify/templates/spec-template.md, .specify/templates/tasks-template.md
Follow-up TODOs: None
-->

<!-- SYNC IMPACT REPORT
Version change: 1.0.0 → 1.1.0
Modified principles: [PROJECT_NAME] → Physical AI and Humanoid Robotics Constitution
Added sections: Physics and Robotics specific requirements
Removed sections: AI-Native Software Development specific elements
Templates requiring updates: ⚠ pending - .specify/templates/plan-template.md, .specify/templates/spec-template.md, .specify/templates/tasks-template.md
Follow-up TODOs: None
-->

# Physical AI and Humanoid Robotics Constitution

## Core Principles

### Accuracy and Verification
Every factual or technical claim must be verified through primary source verification. All claims must be supported by evidence and traceable back to original sources, particularly in physics, robotics, and AI domains.

### Academic Writing Standards
Content must follow clear, precise academic writing standards with Flesch-Kincaid grade level 10-12. Writing must be structured appropriately for academic audiences with physics, robotics, and computer science background.

### Reproducibility Requirements
All research and development work must be reproducible with claims traceable to original sources. Work must be structured to allow others to replicate findings and verify results, especially in experimental robotics and physical AI implementations.

### Research Rigor Standards
Maintain research rigor by preferring peer-reviewed sources with at least 50% of sources being peer-reviewed. All work must meet academic research standards, particularly in the interdisciplinary field of physical AI and humanoid robotics.

### Citation and Plagiarism Policy
Every factual or technical claim must be cited using APA citation style. Zero plagiarism tolerance is enforced with all content subject to plagiarism checking. Special attention must be paid to citing physics principles, robotics frameworks, and AI algorithms.

### Content Quality Standards
All content must meet academic quality standards with length requirements of 5,000-7,000 words and minimum 15 sources. Content must pass fact-checking review before publication, with special attention to physics accuracy and robotics feasibility.

## Additional Constraints

### Technical Requirements
- Format: Docusaurus content → GitHub Pages
- Final export: PDF with embedded citations
- Technology stack: OpenAI Agents/ChatKit SDK, FastAPI, Neon Serverless PostgreSQL, Qdrant Cloud (Free Tier)
- Physics simulation tools: Gazebo, PyBullet, or equivalent
- Robotics frameworks: ROS/ROS2, MoveIt, or equivalent

### Project Scope
- Primary Project: AI/Spec-driven book on Physical AI and Humanoid Robotics
- Secondary Project: Integrated RAG (Retrieval-Augmented Generation) chatbot development
- Chatbot must answer only from book content and refuse answers when supporting content is not retrieved
- No hallucinations allowed in chatbot responses, especially regarding physics principles or robot capabilities

### Physics and Robotics Focus
- Content must accurately represent physics principles (kinematics, dynamics, control theory)
- Robot design and control systems must be technically feasible and grounded in real-world robotics research
- Humanoid locomotion, balance, and manipulation systems must be based on established robotics research
- AI integration with physical systems must reflect real constraints and possibilities

## Development Workflow

### Spec-First Execution
- Produce specifications first before any content or code generation
- Validate all specs against this constitution
- If any conflict arises, stop and report the violation
- Operate as a constitution-bound AI system with Spec > Code, Sources > Assumptions, Accuracy > Speed

### Quality Gates
- All physics and robotics claims verified before inclusion
- Zero plagiarism tolerance maintained
- Passes fact-checking review with physics/robotics expert validation
- All content must be academically structured with verifiable citations
- Clear separation of facts from interpretation required
- Technical feasibility of proposed robot designs and AI systems validated

## Governance

This constitution governs all aspects of the Physical AI and Humanoid Robotics project. All work must comply with these principles and standards. The constitution supersedes all other practices and guidelines. Any work that violates these principles must be halted immediately and reported.

Amendments to this constitution require documentation of the change, approval from project stakeholders, and a migration plan for existing work that may be affected by the changes. All PRs and reviews must verify compliance with these constitutional principles.

**Version**: 1.1.0 | **Ratified**: 2025-12-20 | **Last Amended**: 2025-12-20
