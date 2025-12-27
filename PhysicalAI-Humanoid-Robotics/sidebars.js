
/** @type {import('@docusaurus/plugin-content-docs').SidebarsConfig} */
const sidebars = {
  tutorialSidebar: [
    {
      type: 'category',
      label: '📚 Introduction',
      items: [
        'intro',
      ],
      collapsed: false,
    },
    {
      type: 'category',
      label: '🤖 Module 1: The Robotic Nervous System',
      items: [
        'module-1-ros2/chapter-1-ros2-fundamentals',
        'module-1-ros2/chapter-2-python-agent-integration',
        'module-1-ros2/chapter-3-humanoid-robot-modeling',
      ],
    },
    {
      type: 'category',
      label: '🎮 Module 2: Digital Twin Simulation',
      items: [
        'module-2-digital-twin/physics-simulation',
        'module-2-digital-twin/unity-environments',
        'module-2-digital-twin/sensor-simulation',
      ],
    },
    {
      type: 'category',
      label: '🧠 Module 3: The AI Robot Brain (NVIDIA Isaac)',
      items: [
        'module-3-ai-robot-brain/introduction',
        'module-3-ai-robot-brain/chapter-1-sim',
        'module-3-ai-robot-brain/chapter-2-isaac-ros',
        'module-3-ai-robot-brain/chapter-3-nav2',
        'module-3-ai-robot-brain/quickstart',
        'module-3-ai-robot-brain/summary',
      ],
    },
    {
      type: 'category',
      label: '📖 References',
      items: [
        'references',
        'references/bibliography',
      ],
    },
  ],
};

module.exports = sidebars;