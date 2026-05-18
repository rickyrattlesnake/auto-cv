# Experience Log

## Senior / Staff Software Engineer — TrendAI (TrendMicro) (Mar 2024 – Current)

### Summary

Contributed to the Misconfigurations and Compliance product within the Trend Vision One platform, working across a
large-scale distributed, cloud-native backend. Took on technical leadership responsibilities across quarterly planning,
backlog management, and feature scoping. Also contributed to early pilot releases of AI-driven compliance scanning and
report generation features.

### Experiences

- Led the i18n & l10n efforts of the frontend and reporting pipeline — delivered shared libraries adopted across
  multiple product teams, and intergated to an auto-translations platform service.
- Maintained and evolved a large-scale, multi-region report generation pipeline. Improved observability via CloudWatch
  and Grafana, driving a 60% reduction in error incidence and faster resolution times.
- Architected a solution to embed 2,000+ pages of daily-updated security content into Vision One, automating conversion
  via CI/CD without disrupting content creators.
- Delivered an AI-driven pilot feature for time-series reporting system using Bedrock, agent frameworks, and MCP tools
  on API Gateway and Lambda, querying an ADX Data Lake.
- Contributed to a natural language security rules generator using Bedrock, Mastra, domain-specific agent tools, and
  prompt guardrails.
- Integrated AI-driven auto-translation and verification workflows, delivering shared libraries to expose translations
  as an internal platform service.
- Surfaced feature usage metrics via CloudWatch and Grafana to support data-driven backlog prioritisation.
- Involved in hiring, mentoring, repo documentation automation, and E2E test generation via agent workflows.
- **DRAFT** Reduce load spike on daily report generation and after every scan -> helped a junior engineer implement a queue after a scan, proper domain splitting

### Awards

- Hackathon (May 2025) - 2nd Place
- Hackathon (August 2025) - 2nd Place

### Tech Exposure

- Typescript
- NodeJS
- Lambda
- Step Functions
- DynamoDB
- OpenSearch
- Fargate/ECS
- Bedrock
- Ember
- React
- i18next
- Playwright
- CloudWatch
- Grafana
- CloudFront
- Terraform
- Claude
- Copilot
- Mastra
- LangChain

---

## Senior Software Engineer — TShirt-Ventures (Nov 2022 – Nov 2023)

### Summary

Feature lead for a small engineering team building HeyHubble — a platform connecting NDIS participants with support
providers. Balanced hands-on technical delivery with managing the backlog, aligning stakeholders, and driving process
improvements through retrospectives. Focused on fostering ownership culture, shift-left testing, and domain
understanding within the team.

### Experiences

- Helped architect and implement the backend for the participant portal, novel revenue-stream experiments, and a support
  provider recommendation system, incrementally adopting modular monolith patterns — repositories, adapters — to manage
  growing system complexity.
- Built an event-driven system to query an ML model trained to detect and correct errors in post-extracted invoices.
  Established a reusable pattern for future ML integration and introduced metrics aggregation to measure latency and
  failure rates as a baseline for evaluating similar business processes.
- Worked closely with AWS consultants to plan and pilot a service migration onto new AWS accounts aligned with security
  best practices, in preparation for ISO 27001 certification.
- Implemented analytics capabilities by integrating Segment events into the Databricks data lake, enabling downstream
  event enrichment and analysis.
- Built an externally invoked AWS Lambda to sync the primary and secondary Webflow CMS backends, giving the marketing
  team a simple way to manage SEO page variations without engineering involvement.

### Tech Exposure

- React
- GraphQL
- NextJS
- Sentry
- Live-site culture
- Terraform
- Kubernetes
- Convox
- CircleCI
- FireHydrant
- Auth0
- DevCycle
- Prisma
- Segment
- Playwright
- Postgres
- Redis
- BullMQ
- Databricks

---

## Software Engineer — Brighte (May 2022 – Nov 2022)

### Summary

Worked in a small team to replace a legacy system with a new customer portal for managing green-energy loans.
Contributed across backend and frontend, with a focus on the headless CMS and a shared Design System. The project was
ultimately shelved due to a change in company strategy.

### Experiences

- Set up a KeystoneJS headless CMS backend and a separate Next.js SSR frontend, as part of a broader shift toward a
  TypeScript modular monolith. Contributed to strangling a set of legacy PHP microservices and designing two-way data
  sync between two Postgres databases.
- Contributed to the foundation of a company-wide Design System intended for use across all user-facing applications.

### Tech Exposure

- AWS Fargate
- AWS DMS
- GraphQL
- KeystoneJS
- Next.js
- React
- Postgres
- DACI Framework
- Domain Modelling & DDD.

---

## Senior Software Engineer (L3) — Airtasker (Sep 2020 – Apr 2022)

### Summary

Technical lead for a small team delivering Airtasker's async messaging platform — a capability identified as
foundational to the organisation's microservices migration. Contributed broadly across platform engineering:
performance, observability, shared infrastructure, and product backend.

### Experiences

- Led design and delivery of a fault-tolerant SNS/SQS messaging system, covering architecture, CloudEvent specification,
  producer/consumer libraries, and Terraform modules. Adopted by multiple teams, directly enabling further decoupling of
  the Rails monolith.
- Resolved a memory leak causing gradual server degradation, reducing p95 latency from 1000ms to under 400ms, halving
  memory usage, and clearing several product team SLO violations
- Helped design the backend for the Listings landing page, including a tag-based categorisation system decoupling
  marketing-defined themes from user listings. Covered data modelling, BFF endpoints, and theme management CRUD.
- Helped introduce a Redis caching layer to the BFF service, reducing p95 Listings page load times by 70%.
- Refactored downstream authentication calls in the Node SSR server, cutting p95 latency by ~500ms (~35%) for all
  logged-in users.
- Worked on establishing a shared library repository centralising common microservice concerns: logging, monitoring, and
  framework configuration.
- Extended the React admin panel with new features, introducing gRPC-web and refactoring toward adapter/DI patterns, a
  routing framework, and top-level navigation.

### Awards

- Fierce Creatures Hackathon 2nd Prize

### Tech Exposure

- SQS
- SNS
- Kinesis Firehose
- S3
- IAM
- Prometheus
- Grafana
- Micrometer
- Spring-boot
- Localstack
- Terraform
- MaterialUI
- React
- Gradle

---

## Software Engineer (L2) — Airtasker (Jan 2019 – Sep 2020)

### Summary

Worked within Airtasker's platform engineering function, accelerating the organisation's transition to microservices.
Contributed to foundational tooling, standards, and services adopted across all product teams.

### Experiences

- Helped design and implement a Backend for Frontend service centralising orchestration, view model creation, and
  response formatting across three front-end clients. Covered API contract design in Kotlin/Spring Boot, CI/CD,
  Kubernetes deployment, performance testing, and New Relic monitoring. Became a core architectural component used
  across all product teams.
- Built a Kotlin/Spring Boot chassis giving teams an opinionated starting point for well-formed microservices. Reduced
  new service setup from months to days, with built-in DDD patterns, gRPC-web via Armeria, CI/CD, and Terraform.
- Co-authored a "service essentials" handbook and built an audit tool to track best practice adoption, helping identify
  architectural gaps and prioritise platform work.
- Led migration from Bugsnag to Sentry across all services, halving error aggregation costs and giving every engineer
  direct access to service monitoring.
- Standardised logging, error reporting, and externalised configuration patterns across the web SSR app and Kotlin
  backend services.
- Presented internal Eng-Talks on microservice architecture, event-driven systems, and the service chassis.

### Tech Exposure

- Typescript
- NodeJs
- Kotlin ecosystem
- Spring Boot
- Gradle
- Terraform
- Spring-Data
- R2DBC
- JVM
- Docker
- K8S
- JUnit
- Armeria
- Grpc
- Protobuf
- Microservices
- Chassis
- Hexagonal Architecture
- Mobx
- React
- Reactor

---

## Fullstack Software Engineer — Data Republic (Oct 2018 – Dec 2018)

### Experiences

- Worked in a team building a microservice backend and a web front-end for Governance and Workflow management on a B2B
  data-sharing platform.
- Responsibilities involved writing and maintaining APIs on a NestJS framework and implementing user flows on an
  AngularJS SPA.

### Tech Exposure

- NodeJS
- AngularJS
- Redux
- Microservices
- CQRS
- Camunda

## Advanced Software Engineer — IR (Integrated Research) (Jan 2017 – Sep 2018)

### Summary

Contributed to design and implementation of large-scale data ingestion pipelines using AWS services (IoT, Kinesis,
DynamoDB, Lambda, CloudWatch) to meet the needs of a greenfield UC network troubleshooting project.

### Experiences

- Implemented a call diagnostic/troubleshooting web application using Angular (Webpack, Karma, Istanbul, Jasmine).
- Worked on implementing an SSO SAML solution between an existing Salesforce system, Auth0, and administration services.
- Optimised web app load times and analytics reporting using AWS CloudFront and S3.
- Took on multiple operations roles: creating/sharing git workflows with dev teams (feature branching, code reviews),
  optimising Jenkins pipelines to increase build turnaround time, and administrating GitHub Enterprise, NPM local
  repositories, and shared Angular libs.
- Designed and trialled a new pairing interview for new hires into the cloud development teams.
- Orchestrated and participated in weekly knowledge sharing sessions to share inter-team learnings and develop a
  best-practice team culture.
- Prototyped an application to report and visualise the wireless signal strength of mobile conference call users, which
  fed into a telemetry dashboard.

### Awards

- Hackday Innovation 1st Prize (2017)

### Tech Exposure

- AWS IoT
- Kinesis
- DynamoDB
- Lambda
- Cloudwatch
- CloudFront
- S3
- Angular
- Webpack
- Karma
- Istanbul
- Jasmine
- DevOps

---

## Junior Software Engineer — IR (Integrated Research) (Jan 2016 – Jan 2017)

### Summary

Contributed to greenfield design and development of IR's Skype for Business monitoring solution as part of their
software-as-a-service strategy. Worked across a scalable NodeJS microservices architecture using asynchronous messaging,
and delivered key components including a fault-tolerant MQTT communication library and an embedded AngularJS SPA.

### Experiences

- Contributed to implementing IR's Skype for Business (SFB) monitoring solution to ingest, transform, and analyse
  SIP/SDP and RTP/RTCP event captures, requiring deep domain knowledge of video conferencing protocols.
- Contributed to the design of a collection of NodeJS microservices with asynchronous communication through a message
  broker (RabbitMQ), running encapsulated within a VMware virtual machine.
- Designed and implemented a fault-tolerant async communication patterns library on the MQTT protocol, facilitating
  decoupled, high-throughput service messaging.
- Researched and integrated MongoDB as a persistent store for large volumes of raw packet capture data.
- Built an embedded single page application in AngularJS inside an ASP.NET 3 / C# web server, implementing a minimalist
  UI using Bootstrap 3 and HTML/CSS.
- Automated and optimised builds using GulpJS and NPM scripting to improve dev team process and productivity.

### Awards

- Microsoft SQL Server Certification - 70/461 (2017)

### Tech Exposure

- NodeJS
- Express
- Gulp
- Yarn
- MongoDB
- RabbitMQ
- Microservice Architecture

---

## Graduate Software Engineer — IR (Integrated Research) (Jan 2015 – Dec 2016)

### Summary

Created a responsive real-time visualisation of conference network quality metrics. The UI became a highlight of the
Skype for Business product offering and solidified my learning in D3.JS primitives, CSS, HTML, and JS for user
interaction.

### Experiences

- Worked in a small team implementing reporting and troubleshooting tools for Lync 2013 and Skype for Business.
- Worked closely with the UX Designer to create new web interfaces for our products on an ASP.NET-based web server
  hosted on-premise at client sites.
- Created Sublime Text plugins, syntax highlighters, and linters to ease working with an internal DSL and integration
  and testing tools for the product's ETL processing pipeline.
- Took on scrum-master roles and experimented with Kanban and Scrum processes whilst working in a technologically and
  culturally progressive team within the company.

### Tech Exposure

- HTML
- CSS
- Javascript
- C#
- D3
- ASP.NET
- XML
- VMWare
