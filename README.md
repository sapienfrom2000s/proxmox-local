# Proxmox Local Homelab

A Kubernetes homelab on one HP Mini PC. The machine runs Proxmox VE, and the
cluster runs on three Debian 13 virtual machines. Everything is set up with
code.

## Architecture Overview

A box inside another box runs on it.

![Architecture of the homelab](images/architecture.svg)

## Technology Stack

| Layer                    | Technology                                                                                                   | Purpose                                   |
| :----------------------- | :----------------------------------------------------------------------------------------------------------- | :---------------------------------------- |
| Hypervisor               | [Proxmox VE](https://www.proxmox.com/)                                                                       | Runs the virtual machines                 |
| Base OS                  | [Debian 13](https://www.debian.org/)                                                                         | Operating system of the virtual machines  |
| Infrastructure as Code   | [OpenTofu](https://opentofu.org/)                                                                            | Creates the virtual machines              |
| Configuration Management | [Ansible](https://www.ansible.com/)                                                                          | Installs packages and sets up Kubernetes  |
| Secrets Management       | [Doppler](https://www.doppler.com/)                                                                          | Stores the secrets                        |
| Networking               | [dnsmasq](https://thekelleys.org.uk/dnsmasq/doc.html), [MetalLB](https://metallb.universe.tf/)               | `*.home` names and IPs for services       |
| Gateway                  | [Envoy Gateway](https://gateway.envoyproxy.io/)                                                              | Sends HTTPS requests to the right service |
| TLS Certificates         | [cert-manager](https://cert-manager.io/)                                                                     | Creates the certificates for `*.home`     |
| Container Orchestration  | [Kubernetes](https://kubernetes.io/)                                                                         | One control plane and two workers         |
| GitOps                   | [ArgoCD](https://argoproj.github.io/cd/)                                                                     | Installs apps from this repo              |
| Observability            | [Prometheus](https://prometheus.io/), [Grafana](https://grafana.com/), [Loki](https://grafana.com/oss/loki/) | Metrics, dashboards and logs              |
