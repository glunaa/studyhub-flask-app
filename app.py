from flask import Flask, render_template, jsonify, request
import random, json

app = Flask(__name__)

# ─────────────────────────────────────────────
#  NETWORK+ QUESTIONS  (90 total, 3 x 30)
# ─────────────────────────────────────────────
NET_PLUS_QUESTIONS = [
    # ── Networking Concepts ──
    {"q":"What is the default subnet mask for a Class C network?","options":["255.0.0.0","255.255.0.0","255.255.255.0","255.255.255.128"],"answer":2,"explanation":"Class C uses /24, which is 255.255.255.0."},
    {"q":"Which layer of the OSI model is responsible for end-to-end communication?","options":["Network","Data Link","Transport","Session"],"answer":2,"explanation":"The Transport layer (Layer 4) handles end-to-end delivery and error recovery."},
    {"q":"What port does HTTPS use by default?","options":["80","443","8080","8443"],"answer":1,"explanation":"HTTPS uses TCP port 443."},
    {"q":"Which protocol resolves IP addresses to MAC addresses?","options":["DNS","DHCP","ARP","RARP"],"answer":2,"explanation":"ARP (Address Resolution Protocol) maps IP addresses to MAC addresses."},
    {"q":"What does VLAN stand for?","options":["Virtual Local Area Network","Variable Length Area Network","Virtual LAN Access Node","Very Large Area Network"],"answer":0,"explanation":"VLAN = Virtual Local Area Network, used to segment broadcast domains."},
    {"q":"Which routing protocol uses Dijkstra's shortest path algorithm?","options":["RIP","EIGRP","OSPF","BGP"],"answer":2,"explanation":"OSPF (Open Shortest Path First) uses Dijkstra's SPF algorithm."},
    {"q":"What is the broadcast address of 192.168.1.0/24?","options":["192.168.1.1","192.168.1.254","192.168.1.255","192.168.2.0"],"answer":2,"explanation":"The broadcast address for /24 is the last address: 192.168.1.255."},
    {"q":"Which protocol provides automatic IP address assignment?","options":["DNS","DHCP","NAT","SNMP"],"answer":1,"explanation":"DHCP (Dynamic Host Configuration Protocol) automatically assigns IP addresses."},
    {"q":"What type of cable is used to connect two switches directly?","options":["Straight-through","Crossover","Rollover","Coaxial"],"answer":1,"explanation":"A crossover cable connects like devices (switch-to-switch, PC-to-PC)."},
    {"q":"What does NAT stand for?","options":["Network Access Token","Network Address Translation","Node Allocation Table","None of the above"],"answer":1,"explanation":"NAT translates private IPs to public IPs, allowing multiple devices to share one public address."},
    {"q":"Which OSI layer handles physical addressing (MAC)?","options":["Layer 1","Layer 2","Layer 3","Layer 4"],"answer":1,"explanation":"Layer 2 (Data Link) uses MAC addresses for physical addressing."},
    {"q":"What is the purpose of DNS?","options":["Assign IP addresses","Translate domain names to IPs","Encrypt traffic","Route packets"],"answer":1,"explanation":"DNS resolves human-readable domain names to IP addresses."},
    {"q":"Which protocol is connectionless?","options":["TCP","FTP","UDP","SSH"],"answer":2,"explanation":"UDP is connectionless — it sends data without establishing a session first."},
    {"q":"What is the loopback address?","options":["0.0.0.0","255.255.255.255","127.0.0.1","192.168.0.1"],"answer":2,"explanation":"127.0.0.1 is the IPv4 loopback address used to test local network stack."},
    {"q":"What does STP stand for in networking?","options":["Secure Transfer Protocol","Spanning Tree Protocol","Simple Telnet Protocol","Switch Trunk Port"],"answer":1,"explanation":"STP (Spanning Tree Protocol) prevents switching loops in Ethernet networks."},
    {"q":"Which IPv6 address type is equivalent to a broadcast?","options":["Unicast","Anycast","Multicast","Broadcast"],"answer":2,"explanation":"IPv6 uses multicast instead of broadcast. There is no IPv6 broadcast."},
    {"q":"What is a DMZ in networking?","options":["A secure internal zone","A demilitarized zone between internet and internal network","A type of firewall","A wireless zone"],"answer":1,"explanation":"A DMZ is a perimeter network that exposes external-facing services while protecting the internal LAN."},
    {"q":"Which protocol is used to synchronize time across devices?","options":["SNMP","NTP","TFTP","Syslog"],"answer":1,"explanation":"NTP (Network Time Protocol) synchronizes clocks across network devices."},
    {"q":"What is the maximum transmission unit (MTU) of standard Ethernet?","options":["576","1024","1500","9000"],"answer":2,"explanation":"Standard Ethernet MTU is 1500 bytes. Jumbo frames can go to 9000."},
    {"q":"Which command shows the routing table on a Cisco device?","options":["show ip route","show routes","display routing","show arp"],"answer":0,"explanation":"'show ip route' displays the routing table on Cisco IOS devices."},
    {"q":"What does OSPF use to elect a DR on a broadcast network?","options":["Lowest router ID","Highest priority, then highest router ID","Lowest IP","Random selection"],"answer":1,"explanation":"OSPF elects the DR based on highest priority (default 1), then highest router ID."},
    {"q":"What is the purpose of a default gateway?","options":["Assigns local IPs","Routes traffic to other networks","Provides DNS","Filters traffic"],"answer":1,"explanation":"The default gateway routes packets destined for networks outside the local subnet."},
    {"q":"Which protocol is used to transfer files over port 21?","options":["SFTP","TFTP","FTP","SCP"],"answer":2,"explanation":"FTP uses TCP port 21 for control and port 20 for data transfer."},
    {"q":"What does CIDR stand for?","options":["Classless Inter-Domain Routing","Class Internal Data Routing","Centralized IP Domain Registry","None"],"answer":0,"explanation":"CIDR allows flexible allocation of IP address space without strict class boundaries."},
    {"q":"What is 10.0.0.0/8 an example of?","options":["Public IP","Class B private","Class A private","Link-local"],"answer":2,"explanation":"10.0.0.0/8 is the Class A private address range per RFC 1918."},
    {"q":"Which device operates at OSI Layer 3?","options":["Hub","Switch","Router","Repeater"],"answer":2,"explanation":"Routers operate at Layer 3 (Network) and make forwarding decisions based on IP addresses."},
    {"q":"What is 802.11ac?","options":["A wired Ethernet standard","A wireless LAN standard","A fiber standard","A Bluetooth standard"],"answer":1,"explanation":"802.11ac (Wi-Fi 5) is a wireless LAN standard operating in the 5 GHz band."},
    {"q":"Which port does SSH use?","options":["21","22","23","25"],"answer":1,"explanation":"SSH uses TCP port 22. Telnet uses 23, FTP 21, SMTP 25."},
    {"q":"What is the purpose of SNMP?","options":["Email delivery","Network monitoring and management","File transfer","Address resolution"],"answer":1,"explanation":"SNMP (Simple Network Management Protocol) monitors and manages network devices."},
    {"q":"What does a hub do with incoming frames?","options":["Routes them","Filters by MAC","Broadcasts to all ports","Drops duplicates"],"answer":2,"explanation":"A hub repeats all incoming frames out every port — it has no intelligence."},

    # ── Security ──
    {"q":"What type of attack floods a network with fake ARP replies?","options":["DNS poisoning","ARP spoofing","MAC flooding","SYN flood"],"answer":1,"explanation":"ARP spoofing sends fake ARP replies to associate attacker's MAC with a legitimate IP."},
    {"q":"Which security protocol replaced WEP for wireless?","options":["WPA","WPA2","WPA3","TKIP"],"answer":1,"explanation":"WPA2 (using AES/CCMP) replaced the broken WEP standard."},
    {"q":"What is a firewall ACL used for?","options":["Assigning IPs","Filtering traffic based on rules","Encrypting data","Monitoring bandwidth"],"answer":1,"explanation":"ACLs (Access Control Lists) filter traffic based on IP, port, and protocol rules."},
    {"q":"What attack sends more data than a buffer can hold?","options":["SQL injection","Buffer overflow","XSS","Man-in-the-middle"],"answer":1,"explanation":"Buffer overflow attacks write data beyond allocated memory, potentially executing malicious code."},
    {"q":"Which VPN protocol is commonly used for site-to-site connections?","options":["PPTP","L2TP","IPsec","OpenVPN"],"answer":2,"explanation":"IPsec is widely used for site-to-site VPN tunnels, providing authentication and encryption."},

    # ── Wireless ──
    {"q":"What frequency does 802.11b use?","options":["2.4 GHz","5 GHz","6 GHz","900 MHz"],"answer":0,"explanation":"802.11b operates in the 2.4 GHz band with max speed of 11 Mbps."},
    {"q":"What is SSID?","options":["Secure Station ID","Service Set Identifier","Switch Spanning ID","Signal Strength Index"],"answer":1,"explanation":"SSID is the name of a wireless network that clients use to identify and connect."},
    {"q":"How many non-overlapping channels exist in the 2.4 GHz band (US)?","options":["3","5","11","14"],"answer":0,"explanation":"In the 2.4 GHz band, channels 1, 6, and 11 are the 3 non-overlapping channels."},

    # ── Troubleshooting ──
    {"q":"Which command tests basic IP connectivity?","options":["tracert","ping","nslookup","netstat"],"answer":1,"explanation":"'ping' uses ICMP echo request/reply to test connectivity between two hosts."},
    {"q":"What does 'traceroute' show?","options":["Open ports","Hop-by-hop path to a destination","ARP table","DNS records"],"answer":1,"explanation":"Traceroute reveals each hop along the path to a destination, showing latency per hop."},
    {"q":"What does a 169.254.x.x address indicate?","options":["DHCP assigned","Static IP","APIPA — DHCP failed","VPN address"],"answer":2,"explanation":"APIPA (Automatic Private IP Addressing) assigns 169.254.x.x when DHCP is unavailable."},

    # ── More Concepts ──
    {"q":"What is the difference between a router and a Layer 3 switch?","options":["No difference","Layer 3 switches use hardware ASICs for faster routing","Routers are cheaper","Layer 3 switches can't do NAT"],"answer":1,"explanation":"Layer 3 switches use hardware-based ASICs for wire-speed routing within the LAN."},
    {"q":"What does QoS stand for?","options":["Quality of Speed","Queue of Service","Quality of Service","Quantum of Signal"],"answer":2,"explanation":"QoS prioritizes certain types of traffic (e.g., VoIP) to ensure performance."},
    {"q":"What is a trunk port?","options":["A port connecting to the internet","A port carrying multiple VLANs","A port with PoE","A blocked STP port"],"answer":1,"explanation":"A trunk port carries traffic for multiple VLANs using 802.1Q tagging."},
    {"q":"Which protocol is used for email retrieval and keeps mail on server?","options":["SMTP","POP3","IMAP","MIME"],"answer":2,"explanation":"IMAP keeps messages on the server and allows access from multiple clients. POP3 downloads and deletes."},
    {"q":"What is a botnet?","options":["A fast mesh network","A collection of compromised computers controlled by an attacker","A type of firewall","A wireless mesh"],"answer":1,"explanation":"A botnet is a network of infected machines controlled remotely, often used for DDoS attacks."},
    {"q":"What does 802.1Q provide?","options":["Wireless encryption","VLAN tagging on trunk links","Port security","Power over Ethernet"],"answer":1,"explanation":"802.1Q is the standard for VLAN tagging, adding a 4-byte tag to Ethernet frames."},
    {"q":"What is link aggregation (LACP)?","options":["Combining multiple physical links into one logical link","A wireless bonding protocol","A redundancy protocol for routers","A type of NAT"],"answer":0,"explanation":"LACP (802.3ad) bonds multiple physical interfaces for increased bandwidth and redundancy."},
    {"q":"What does RADIUS provide?","options":["IP routing","Centralized authentication, authorization, accounting","Network address translation","Spanning tree"],"answer":1,"explanation":"RADIUS provides AAA (Authentication, Authorization, Accounting) for network access control."},
    {"q":"Which cable type is immune to electromagnetic interference?","options":["UTP","STP","Coaxial","Fiber optic"],"answer":3,"explanation":"Fiber optic cable uses light, making it completely immune to EMI."},
    {"q":"What is the purpose of a proxy server?","options":["Route between subnets","Act as intermediary for client requests","Provide DHCP","Monitor wireless"],"answer":1,"explanation":"A proxy server intercepts client requests, providing caching, filtering, and anonymization."},
    {"q":"What is a zero-day vulnerability?","options":["A bug patched same day","An unknown vulnerability with no available patch","An expired certificate","A failed audit"],"answer":1,"explanation":"A zero-day is a vulnerability unknown to the vendor, for which no patch exists yet."},

    # ── Cloud/Virtualization basics ──
    {"q":"What is SDN (Software Defined Networking)?","options":["Networking with no hardware","Decoupling control plane from data plane","A type of VPN","A routing protocol"],"answer":1,"explanation":"SDN separates the control plane (decisions) from the data plane (forwarding) for centralized management."},
    {"q":"What is network virtualization?","options":["Using Wi-Fi only","Creating multiple virtual networks on shared physical infrastructure","Encrypting all traffic","A cloud service"],"answer":1,"explanation":"Network virtualization abstracts physical hardware to create multiple isolated virtual networks."},
    {"q":"What port does RDP use?","options":["3389","3306","5900","8080"],"answer":0,"explanation":"RDP (Remote Desktop Protocol) uses TCP port 3389."},
    {"q":"Which protocol sends log messages to a centralized server?","options":["SNMP","Syslog","NTP","TFTP"],"answer":1,"explanation":"Syslog is the standard protocol for sending system log/event messages to a central collector."},
    {"q":"What is the purpose of a load balancer?","options":["Block malicious traffic","Distribute traffic across multiple servers","Encrypt data","Assign IPs"],"answer":1,"explanation":"A load balancer distributes incoming requests across multiple backend servers for performance and availability."},
    {"q":"What does IDS stand for?","options":["Internet Defense System","Intrusion Detection System","IP Distribution Service","Internal DNS Server"],"answer":1,"explanation":"IDS monitors network traffic for suspicious activity and alerts administrators."},
    {"q":"What is the difference between IDS and IPS?","options":["No difference","IPS can actively block threats; IDS only detects","IDS is hardware; IPS is software","IPS is older technology"],"answer":1,"explanation":"IDS detects and alerts; IPS (Intrusion Prevention System) can actively block malicious traffic."},
    {"q":"Which topology connects all devices to a central switch?","options":["Bus","Ring","Star","Mesh"],"answer":2,"explanation":"Star topology connects all devices to a central switch/hub. Most common in modern LANs."},
    {"q":"What is MPLS?","options":["A type of Wi-Fi","Multi-Protocol Label Switching — fast WAN routing using labels","A VPN protocol","A firewall standard"],"answer":1,"explanation":"MPLS forwards packets using short path labels rather than long IP addresses, enabling fast WAN routing."},
    {"q":"What does 'half-duplex' mean?","options":["One direction at a time","Both directions simultaneously","No data transmission","Encrypted transmission"],"answer":0,"explanation":"Half-duplex allows communication in both directions, but only one direction at a time (e.g., walkie-talkie)."},
]

# ─────────────────────────────────────────────
#  AWS CLOUD PRACTITIONER QUESTIONS  (60 total)
# ─────────────────────────────────────────────
AWS_QUESTIONS = [
    {"q":"What is the AWS shared responsibility model?","options":["AWS is responsible for everything","Customer is responsible for everything","AWS manages infrastructure security; customer manages security IN the cloud","Varies by region"],"answer":2,"explanation":"AWS secures the underlying infrastructure (hardware, facilities). Customers secure their data, apps, OS configurations, etc."},
    {"q":"Which AWS service provides scalable object storage?","options":["EBS","EFS","S3","Glacier"],"answer":2,"explanation":"Amazon S3 (Simple Storage Service) provides scalable, durable object storage."},
    {"q":"What does EC2 stand for?","options":["Elastic Container Cloud","Elastic Compute Cloud","Enterprise Cloud Computing","Extended Cloud Compute"],"answer":1,"explanation":"EC2 = Elastic Compute Cloud — provides resizable virtual machines in the cloud."},
    {"q":"Which service provides a managed relational database?","options":["DynamoDB","ElastiCache","RDS","Redshift"],"answer":2,"explanation":"Amazon RDS (Relational Database Service) manages relational databases like MySQL, PostgreSQL, Oracle, and SQL Server."},
    {"q":"What is an AWS Region?","options":["A single data center","A geographic area with multiple Availability Zones","A CDN edge location","A VPC boundary"],"answer":1,"explanation":"A Region is a geographic area containing 2+ Availability Zones (isolated data centers)."},
    {"q":"What is an Availability Zone?","options":["A virtual private cloud","One or more discrete data centers with redundant power/networking","A geographic region","An IAM boundary"],"answer":1,"explanation":"An AZ is one or more physically separate data centers within a Region."},
    {"q":"Which service manages user access and permissions?","options":["Shield","WAF","IAM","GuardDuty"],"answer":2,"explanation":"IAM (Identity and Access Management) controls who can access AWS services and resources."},
    {"q":"What is the AWS Free Tier?","options":["A paid support plan","Free services/usage limits for new accounts (12 months for some, always-free for others)","A discount for nonprofits","Free data transfer"],"answer":1,"explanation":"AWS Free Tier offers limited free usage for 12 months after signup, plus some always-free services."},
    {"q":"Which pricing model provides the highest EC2 discount for a commitment?","options":["On-Demand","Spot","Reserved Instances","Dedicated Hosts"],"answer":2,"explanation":"Reserved Instances offer up to 72% savings vs On-Demand in exchange for a 1 or 3-year commitment."},
    {"q":"What is Amazon CloudFront?","options":["A DNS service","A CDN that delivers content from edge locations","A load balancer","A VPN service"],"answer":1,"explanation":"CloudFront is AWS's CDN (Content Delivery Network) that caches content at edge locations globally."},
    {"q":"Which service provides serverless compute?","options":["EC2","ECS","Lambda","Fargate"],"answer":2,"explanation":"AWS Lambda runs code without provisioning servers — you pay only for execution time."},
    {"q":"What is a VPC?","options":["Virtual Private Compute","Virtual Protected Container","Virtual Private Cloud","Variable Pricing Calculator"],"answer":2,"explanation":"A VPC is an isolated virtual network within AWS where you launch your resources."},
    {"q":"Which service provides managed NoSQL database?","options":["RDS","Aurora","DynamoDB","Redshift"],"answer":2,"explanation":"DynamoDB is AWS's fully managed NoSQL key-value and document database service."},
    {"q":"What is the AWS Well-Architected Framework pillars count?","options":["4","5","6","7"],"answer":2,"explanation":"The AWS Well-Architected Framework has 6 pillars: Operational Excellence, Security, Reliability, Performance, Cost, and Sustainability."},
    {"q":"Which service sends notifications via email, SMS, or HTTP?","options":["SQS","SNS","SES","EventBridge"],"answer":1,"explanation":"SNS (Simple Notification Service) is a pub/sub messaging service for notifications."},
    {"q":"What is Amazon Route 53?","options":["A load balancer","A DNS and traffic routing service","A CDN","A VPN service"],"answer":1,"explanation":"Route 53 is AWS's scalable DNS service that also provides health checking and traffic routing."},
    {"q":"Which service is used to decouple applications with a message queue?","options":["SNS","SQS","Kinesis","EventBridge"],"answer":1,"explanation":"SQS (Simple Queue Service) provides a managed message queue for decoupling application components."},
    {"q":"What does EBS stand for?","options":["Elastic Block Storage","Elastic Bucket Service","External Backup System","Elastic Bandwidth Service"],"answer":0,"explanation":"EBS (Elastic Block Store) provides persistent block storage volumes for EC2 instances."},
    {"q":"Which service provides DDoS protection?","options":["WAF","Shield","GuardDuty","Macie"],"answer":1,"explanation":"AWS Shield provides managed DDoS protection. Shield Advanced offers enhanced protection with 24/7 support."},
    {"q":"What is the AWS pricing philosophy?","options":["Annual contracts only","Pay as you go, pay less when you reserve, pay less as you use more","Fixed monthly pricing","Per-user licensing"],"answer":1,"explanation":"AWS pricing is based on: pay-as-you-go, volume discounts, and savings for committed use."},
    {"q":"Which support plan includes a Technical Account Manager (TAM)?","options":["Basic","Developer","Business","Enterprise"],"answer":3,"explanation":"Only the Enterprise support plan includes a dedicated Technical Account Manager."},
    {"q":"What is Amazon ECS?","options":["Elastic Container Service — runs Docker containers","Elastic Compute Service","Extended Cloud Storage","Elastic CDN Service"],"answer":0,"explanation":"ECS is AWS's container orchestration service for running Docker containers."},
    {"q":"Which service enables infrastructure as code?","options":["OpsWorks","CloudFormation","Elastic Beanstalk","Systems Manager"],"answer":1,"explanation":"CloudFormation provisions AWS infrastructure using JSON/YAML templates (Infrastructure as Code)."},
    {"q":"What is AWS Trusted Advisor?","options":["A consulting service","An automated tool providing best-practice recommendations across cost, security, performance, and fault tolerance","A support ticket system","A compliance checker"],"answer":1,"explanation":"Trusted Advisor scans your account and provides real-time recommendations across multiple categories."},
    {"q":"Which service provides a fully managed data warehouse?","options":["RDS","Aurora","DynamoDB","Redshift"],"answer":3,"explanation":"Amazon Redshift is a fully managed petabyte-scale data warehouse for analytics."},
    {"q":"What is the AWS Marketplace?","options":["An e-commerce site","A digital catalog of third-party software and services deployable on AWS","A job board","A hardware store"],"answer":1,"explanation":"AWS Marketplace is a digital catalog where customers can find, buy, and deploy third-party software."},
    {"q":"Which service monitors AWS resources and applications?","options":["CloudTrail","CloudWatch","Config","Inspector"],"answer":1,"explanation":"CloudWatch collects metrics, logs, and events for monitoring and alerting on AWS resources."},
    {"q":"What does CloudTrail record?","options":["Network traffic","API calls made in your AWS account","Resource metrics","Cost data"],"answer":1,"explanation":"CloudTrail logs all API calls (who did what, when, from where) for auditing and compliance."},
    {"q":"What is Amazon Elastic Beanstalk?","options":["A container service","A PaaS that automatically handles deployment, scaling, and health monitoring for web apps","A serverless service","A database service"],"answer":1,"explanation":"Elastic Beanstalk is a PaaS that abstracts infrastructure management — you just upload your code."},
    {"q":"Which of the following is a benefit of cloud computing?","options":["Capital expenditure model","Unlimited control over physical hardware","Trade fixed expense for variable expense","No security responsibility"],"answer":2,"explanation":"Cloud computing shifts from CapEx (buy hardware) to OpEx (pay-as-you-use), reducing upfront costs."},
    {"q":"What is Amazon Glacier used for?","options":["Fast object storage","Long-term archival storage at low cost","In-memory caching","Block storage"],"answer":1,"explanation":"S3 Glacier provides low-cost archival storage for data that is infrequently accessed (retrieval in minutes to hours)."},
    {"q":"What is high availability in AWS?","options":["100% uptime guaranteed","Designing systems to remain operational even when components fail","Maximum performance","Free support"],"answer":1,"explanation":"High availability means architecting systems to minimize downtime by distributing across multiple AZs/Regions."},
    {"q":"Which service performs vulnerability scanning on EC2 instances?","options":["GuardDuty","Inspector","Macie","Shield"],"answer":1,"explanation":"Amazon Inspector automatically scans EC2 instances and container images for vulnerabilities."},
    {"q":"What is Amazon Macie?","options":["A DDoS protection service","A data security service using ML to discover and protect sensitive data in S3","A DNS service","A compute service"],"answer":1,"explanation":"Macie uses machine learning to discover, classify, and protect sensitive data (like PII) in S3."},
    {"q":"What does 'elasticity' mean in cloud computing?","options":["Flexible contracts","Ability to automatically scale resources up or down based on demand","Free tier resources","Geographic distribution"],"answer":1,"explanation":"Elasticity allows systems to automatically grow or shrink resources to match current demand."},
    {"q":"What is AWS Organizations?","options":["A HR system","A service to centrally manage multiple AWS accounts","A project management tool","A billing tool only"],"answer":1,"explanation":"AWS Organizations allows central management of multiple AWS accounts, including consolidated billing and policy controls."},
    {"q":"Which AWS compute option is best for short, event-driven workloads?","options":["EC2 Reserved","EC2 Spot","Lambda","Dedicated Hosts"],"answer":2,"explanation":"Lambda is ideal for short-duration, event-driven functions — no server management, billed per execution."},
    {"q":"What is a Security Group in AWS?","options":["An IAM group for security admins","A virtual firewall at the instance level controlling inbound/outbound traffic","A network ACL","A compliance framework"],"answer":1,"explanation":"Security Groups act as stateful virtual firewalls for EC2 instances, controlling allowed traffic."},
    {"q":"What is the difference between a Security Group and a Network ACL?","options":["No difference","Security Groups are stateful (instance-level); NACLs are stateless (subnet-level)","NACLs are newer","Security Groups apply to subnets"],"answer":1,"explanation":"Security Groups are stateful and apply to instances. NACLs are stateless and apply to subnets, evaluating every packet."},
    {"q":"What is AWS Config?","options":["A configuration file service","A service that tracks resource configuration changes over time","A cost tool","An IAM feature"],"answer":1,"explanation":"AWS Config continuously monitors and records AWS resource configurations, enabling compliance auditing."},
    {"q":"Which service provides managed Kubernetes?","options":["ECS","EKS","Fargate","ECR"],"answer":1,"explanation":"EKS (Elastic Kubernetes Service) is AWS's managed Kubernetes container orchestration service."},
    {"q":"What is an Internet Gateway?","options":["A VPN endpoint","A component that allows communication between a VPC and the internet","A load balancer","A DNS resolver"],"answer":1,"explanation":"An Internet Gateway (IGW) enables internet connectivity for resources in a public subnet of a VPC."},
    {"q":"What is a NAT Gateway used for?","options":["Public subnet internet access","Allows private subnet instances to access the internet without being directly accessible from internet","VPN tunneling","DNS resolution"],"answer":1,"explanation":"A NAT Gateway allows instances in private subnets to initiate outbound internet connections while blocking inbound."},
    {"q":"What pricing model suits unpredictable, fault-tolerant workloads at lowest cost?","options":["On-Demand","Reserved","Spot Instances","Dedicated Hosts"],"answer":2,"explanation":"Spot Instances use unused EC2 capacity at up to 90% discount — ideal for fault-tolerant/flexible workloads."},
    {"q":"What is the AWS CAF?","options":["Cloud Adoption Framework — guidance for cloud migration","Cloud Access Firewall","Certified AWS Foundation","Cost Analysis Framework"],"answer":0,"explanation":"The Cloud Adoption Framework provides guidance across 6 perspectives to help organizations adopt AWS successfully."},
    {"q":"Which AWS service provides global anycast DNS?","options":["CloudFront","Route 53","Global Accelerator","Transit Gateway"],"answer":2,"explanation":"AWS Global Accelerator uses the AWS global network and anycast IP addresses to improve application availability and performance."},
    {"q":"What is Amazon Aurora?","options":["A NoSQL database","A MySQL/PostgreSQL-compatible relational database built for the cloud with high performance","A caching service","A data warehouse"],"answer":1,"explanation":"Aurora is a cloud-native relational database offering up to 5x MySQL and 3x PostgreSQL performance."},
    {"q":"What does the principle of least privilege mean in IAM?","options":["Give all users admin access","Grant only the minimum permissions necessary to perform a task","Use temporary credentials only","Deny all by default permanently"],"answer":1,"explanation":"Least privilege means users/services only get the permissions they absolutely need — nothing more."},
    {"q":"What is Amazon ElastiCache?","options":["A disk caching service","A managed in-memory caching service (Redis/Memcached)","A CDN cache","An S3 accelerator"],"answer":1,"explanation":"ElastiCache provides managed Redis and Memcached for low-latency in-memory caching."},
    {"q":"What is AWS Direct Connect?","options":["A VPN service","A dedicated private network connection between your data center and AWS","A peering service","A CDN connection"],"answer":1,"explanation":"Direct Connect provides a dedicated, private network link between on-premises and AWS, bypassing the public internet."},
    {"q":"What is the Principle of Fault Isolation in AWS?","options":["Never use multiple AZs","Designing so that failures in one component don't cascade to others","Using only one Region","Disabling auto-scaling"],"answer":1,"explanation":"Fault isolation (bulkhead pattern) ensures that a failure in one AZ/component doesn't take down the entire system."},
]

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/netplus')
def netplus():
    return render_template('netplus.html')

@app.route('/netplus/test')
def netplus_test():
    return render_template('test.html', exam_type='netplus', title='Network+ Practice Test')

@app.route('/vlsm')
def vlsm():
    return render_template('vlsm.html')

@app.route('/cli')
def cli():
    return render_template('cli.html')

@app.route('/aws')
def aws():
    return render_template('aws.html')

@app.route('/aws/test')
def aws_test():
    return render_template('test.html', exam_type='aws', title='AWS Cloud Practitioner Practice Test')

@app.route('/vpc-builder')
def vpc_builder():
    return render_template('vpc_builder.html')

@app.route('/api/questions/<exam_type>')
def get_questions(exam_type):
    if exam_type == 'netplus':
        pool = NET_PLUS_QUESTIONS
    elif exam_type == 'aws':
        pool = AWS_QUESTIONS
    else:
        return jsonify([])
    sample = random.sample(pool, min(30, len(pool)))
    return jsonify(sample)

@app.route('/api/vlsm', methods=['POST'])
def solve_vlsm():
    data = request.json
    ip = data.get('network', '192.168.1.0')
    prefix = int(data.get('prefix', 24))
    subnets_needed = data.get('subnets', [])

    results = []
    ip_parts = list(map(int, ip.split('.')))
    ip_int = (ip_parts[0]<<24)|(ip_parts[1]<<16)|(ip_parts[2]<<8)|ip_parts[3]
    current = ip_int

    for size in sorted(subnets_needed, reverse=True):
        hosts_needed = size + 2  # network + broadcast
        bits = 0
        while (2**bits) < hosts_needed:
            bits += 1
        subnet_prefix = 32 - bits
        subnet_size = 2**bits

        # align
        if current % subnet_size != 0:
            current = ((current // subnet_size) + 1) * subnet_size

        network_addr = current
        broadcast_addr = current + subnet_size - 1
        first_host = network_addr + 1
        last_host = broadcast_addr - 1

        def to_ip(n):
            return f"{(n>>24)&255}.{(n>>16)&255}.{(n>>8)&255}.{n&255}"

        results.append({
            "hosts_requested": size,
            "subnet": f"{to_ip(network_addr)}/{subnet_prefix}",
            "mask": to_ip((0xFFFFFFFF << bits) & 0xFFFFFFFF),
            "network": to_ip(network_addr),
            "first_host": to_ip(first_host),
            "last_host": to_ip(last_host),
            "broadcast": to_ip(broadcast_addr),
            "usable_hosts": subnet_size - 2
        })
        current += subnet_size

    return jsonify(results)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
