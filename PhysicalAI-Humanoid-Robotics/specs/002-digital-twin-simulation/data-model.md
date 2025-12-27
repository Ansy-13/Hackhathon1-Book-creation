# Data Model: Digital Twin (Gazebo & Unity) Documentation

## Entity: Docusaurus Chapter

**Description**: A structured document containing educational content about digital twin technologies

**Fields**:
- title: String (chapter title)
- slug: String (URL-friendly identifier)
- author: String (author information)
- created_date: Date (date of creation)
- last_modified: Date (last update)
- word_count: Integer (length of content)
- learning_objectives: Array<String> (what students should learn)
- prerequisites: Array<String> (required knowledge)
- content: String (main chapter content in Markdown)
- code_examples: Array<CodeExample> (embedded code snippets)
- diagrams: Array<Diagram> (visual aids)
- references: Array<Reference> (citations)
- exercises: Array<Exercise> (practice problems)

**Validation rules**:
- word_count must be between 1333-2000 (for 3 chapters to reach 4000-6000 total)
- learning_objectives must contain 3-5 items
- content must follow Docusaurus Markdown format

## Entity: CodeExample

**Description**: A code snippet demonstrating a concept or implementation

**Fields**:
- id: String (unique identifier)
- language: String (programming language)
- title: String (brief description)
- code: String (actual code content)
- explanation: String (what the code does)
- related_concepts: Array<String> (topics this example covers)

**Validation rules**:
- language must be a supported syntax highlighting language
- code must be syntactically correct
- explanation must be 1-2 sentences

## Entity: Diagram

**Description**: Visual representation of a concept or system

**Fields**:
- id: String (unique identifier)
- title: String (brief description)
- file_path: String (path to image file)
- alt_text: String (accessibility text)
- description: String (detailed explanation)
- type: String (architecture, workflow, component, etc.)

**Validation rules**:
- file_path must exist in the documentation repository
- alt_text required for accessibility
- type must be one of predefined values

## Entity: Reference

**Description**: Academic or technical citation

**Fields**:
- id: String (unique identifier)
- title: String (publication title)
- authors: Array<String> (author names)
- year: Integer (publication year)
- source: String (journal, conference, or website)
- url: String (optional link)
- citation_type: String (journal, conference, book, web, etc.)
- apa_citation: String (properly formatted APA citation)

**Validation rules**:
- apa_citation must follow APA 7th edition format
- At least 50% must be peer-reviewed sources
- All citations must be verifiable

## Entity: Exercise

**Description**: Practice problem for student assessment

**Fields**:
- id: String (unique identifier)
- title: String (brief description)
- description: String (detailed problem statement)
- difficulty: String (beginner, intermediate, advanced)
- expected_outcome: String (what student should achieve)
- hints: Array<String> (optional guidance)
- solution: String (expected solution)

**Validation rules**:
- difficulty must be one of predefined values
- description must be clear and actionable
- solution must be testable

## Entity: Physics Simulation Model

**Description**: Representation of physical properties in Gazebo including mass, friction, collision properties, and joint constraints

**Fields**:
- id: String (unique identifier)
- name: String (model name)
- sdf_file: String (path to SDF file)
- mass: Float (in kilograms)
- inertia: Object (inertia tensor values)
- friction_coefficient: Float (static friction value)
- restitution_coefficient: Float (bounciness factor)
- collision_mesh: String (collision geometry)
- visual_mesh: String (visual geometry)
- joints: Array<Joint> (connected joints)
- initial_position: Object (starting position in 3D space)
- initial_orientation: Object (starting rotation)

**Validation rules**:
- mass must be positive
- friction_coefficient between 0 and 1
- restitution_coefficient between 0 and 1
- SDF file must be valid XML

## Entity: Joint

**Description**: Connection between two links in a physics simulation

**Fields**:
- id: String (unique identifier)
- type: String (revolute, prismatic, fixed, etc.)
- parent_link: String (name of parent link)
- child_link: String (name of child link)
- axis: Object (rotation/translation axis)
- limits: Object (min/max values for joint movement)
- initial_position: Float (starting position)

**Validation rules**:
- type must be one of supported joint types
- limits must be valid for the joint type

## Entity: Sensor Data

**Description**: Simulated output from LiDAR, depth cameras, and IMUs with realistic noise characteristics

**Fields**:
- id: String (unique identifier)
- sensor_type: String (lidar, depth_camera, imu, etc.)
- data_format: String (pointcloud, depth_map, acceleration_vector, etc.)
- frequency: Float (data generation rate in Hz)
- noise_model: String (type of noise simulation)
- parameters: Object (specific noise parameters)
- output_topic: String (ROS topic name, if applicable)

**Validation rules**:
- frequency must be positive
- noise_model must be implemented in simulation
- output_topic must follow ROS naming conventions

## Entity: Unity Environment

**Description**: 3D scene in Unity with rendering, lighting, and interaction elements for digital twin applications

**Fields**:
- id: String (unique identifier)
- name: String (environment name)
- scene_file: String (Unity scene file path)
- lighting_settings: Object (lighting configuration)
- materials: Array<String> (material references)
- textures: Array<String> (texture file paths)
- interaction_objects: Array<String> (interactive elements)
- rendering_quality: String (low, medium, high, ultra)
- target_platforms: Array<String> (platforms to support)

**Validation rules**:
- scene_file must be a valid Unity scene
- target_platforms must be supported by Unity version
- rendering_quality must be one of predefined values