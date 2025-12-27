import React from 'react';
import clsx from 'clsx';
import Link from '@docusaurus/Link';
import useDocusaurusContext from '@docusaurus/useDocusaurusContext';
import Layout from '@theme/Layout';

import Heading from '@theme/Heading';
import styles from './index.module.css';

function HomepageHeader() {
  const {siteConfig} = useDocusaurusContext();
  return (
    <header className={clsx('hero hero--primary', styles.heroBanner)}>
      <div className="container">
        <Heading as="h1" className="hero__title">
          {siteConfig.title}
        </Heading>
        <p className="hero__subtitle">{siteConfig.tagline}</p>
        <div className={styles.buttons}>
          <Link
            className="button button--primary button--lg"
            to="/intro">
            Read the Book - 5min ⏱️
          </Link>
          <Link
            className="button button--secondary button--lg"
            to="/module-1-ros2/chapter-1-ros2-fundamentals">
            Start Learning
          </Link>
        </div>
      </div>
    </header>
  );
}

export default function Home() {
  const {siteConfig} = useDocusaurusContext();
  return (
    <Layout
      title={`Welcome to ${siteConfig.title}`}
      description="Educational Resource for Physical AI & Humanoid Robotics">
      <HomepageHeader />
      <main>
        <section className={styles.frontPageSection}>
          <div className="container padding-horiz--md">
            <div className="row">
              <div className="col col--10 col--offset-1">
                <h2 className={styles.frontPageTitle}>About this Educational Resource</h2>
                <p className={styles.frontPageText}>
                  Welcome to Physical AI Humanoid Robotics - an educational resource for graduate and advanced undergraduate students
                  in Physical AI & Humanoid Robotics. This comprehensive guide covers both theoretical understanding
                  and practical implementation examples with modern, accessible content design.
                </p>

                <div className={styles.technicalHighlight}>
                  <h3 className={styles.frontPageSubtitle}>Core Learning Modules</h3>
                  <p className={styles.frontPageText}>
                    Our curriculum is structured into progressive modules that build upon each other,
                    taking you from fundamental concepts to advanced implementations in humanoid robotics.
                  </p>

                  <div className="row" style={{marginTop: '2rem'}}>
                    <div className="col col--4">
                      <div className={styles['feature-card']}>
                        <h3>ROS 2 Fundamentals</h3>
                        <p>Learn the Robot Operating System framework essential for robotics development.</p>
                      </div>
                    </div>
                    <div className="col col--4">
                      <div className={styles['feature-card']}>
                        <h3>Digital Twin Simulation</h3>
                        <p>Master simulation environments for testing and validating your robotics algorithms.</p>
                      </div>
                    </div>
                    <div className="col col--4">
                      <div className={styles['feature-card']}>
                        <h3>AI Robot Brain</h3>
                        <p>Implement intelligent control systems using NVIDIA Isaac for autonomous behavior.</p>
                      </div>
                    </div>
                  </div>
                </div>

                <h3 className={styles.frontPageSubtitle}>What You'll Learn</h3>
                <ul className={styles.frontPageList}>
                  <li>ROS 2 fundamentals (nodes, topics, services)</li>
                  <li>Python agent integration with ROS 2 controllers</li>
                  <li>Humanoid robot modeling using URDF</li>
                  <li>Advanced robotics concepts and applications</li>
                  <li>Real-world implementation strategies</li>
                </ul>

                <h3 className={styles.frontPageSubtitle}>Learning Approach</h3>
                <p className={styles.frontPageText}>
                  This resource combines theoretical understanding with practical implementation examples,
                  designed specifically for students and developers learning Physical AI and humanoid robotics.
                  Each module includes hands-on exercises and real-world applications.
                </p>

                <div style={{textAlign: 'center', marginTop: '2rem', marginBottom: '2rem'}}>
                  <Link
                    className="button button--primary button--lg"
                    to="/intro">
                    Begin Your Learning Journey
                  </Link>
                </div>
              </div>
            </div>
          </div>
        </section>
      </main>
    </Layout>
  );
}