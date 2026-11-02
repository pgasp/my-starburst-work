**Attendees:**
- David Claude — Claranet
- Tobien Traore — Claranet
- Kumar Datla — Starburst, Resident Solutions Architect
- Lucie Canuet — Starburst, Project Manager
- Pascal Gasp — Starburst
- Stéphane De Graeve — INCA, Chef De Projet MŒ
- Thierry Salmon-Legagneur — Starburst, ET Du Sud Account Executive

**Action Items:**
- David to complete Datadog configuration and confirm no remaining items outstanding
- David / Claranet to set up Splunk HEC token and provide host + port (8088) to Kumar
- Claranet to deploy Fluent Bit DaemonSet with NFS persistent volume mounting Starburst log directory
- Kumar to validate Splunk log forwarding end-to-end (index=starburst_logs) once Fluent Bit is deployed
- David / Claranet to configure NFS PersistentVolume (`starburst-logs-pv`) and PVC (`starburst-logs-pvc`) per Kumar's spec
- Kumar to complete final onboarding checklist once monitoring is closed

**Meeting Summary:**
- Datadog monitoring already operational with two dedicated monitors: URL reachability check and Kubernetes pod status alerting.
- Splunk not yet configured or available on Claranet side; blocking final onboarding closure.
- Kumar provided full Splunk log forwarding architecture: Starburst logs → Fluent Bit collector → Splunk via HEC.
- NFS persistent volume approach agreed to attach Starburst log directory (`/data/starburst/var/log`) to pods, enabling Fluent Bit to tail `server.log` and `http-server.log`.
- Monitoring is the last remaining open item before onboarding can be formally closed.
- Regular bi-weekly status call with INCA (Stéphane) rescheduled — Thierry to follow up next week.
- Kerberos issue flagged in April 28 status report: fix expected in next LTS release (May, date TBC) — see JIRA [ENG-1682](https://starburstdata.atlassian.net/browse/ENG-1682).

*(No Chorus recording — session based on email thread and Slack updates)*

---------

# INCA Monitoring Setup — Datadog & Splunk Integration (Claranet)

Wednesday, 29 Apr 26

## Context

- Onboarding is near-complete; monitoring is the sole remaining open item before production sign-off.
- Production deployment still targeted **mid-to-late May** pending user adoption over coming weeks.

## Datadog — Status: ✅ Operational

- Claranet has two monitors in place:
  1. **URL reachability** — checks Starburst endpoint is responding.
  2. **Kubernetes pod status** — alerts if any pod enters a failing state.
- No remaining Datadog items identified.

## Splunk — Status: 🔴 Not yet configured

- Splunk agent not yet available or configured on Claranet side.
- Agreed architecture: **Starburst logs → Fluent Bit → Splunk via HEC**.

### Starburst Log Configuration (Helm values)

Enable JSON log output for coordinator and worker:

```yaml
coordinator:
  additionalProperties: |
    log.format=json
    log.path=/data/starburst/var/log/server.log
    http-server.log.enabled=true

worker:
  etcFiles:
    properties:
      config.properties: |
        log.format=json
        log.path=/data/starburst/var/log/server.log
        http-server.log.enabled=true
```

### NFS Persistent Volume Setup

Attach an NFS volume to expose Starburst log directory to Fluent Bit:

```yaml
# starburst-logs-pv.yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: starburst-logs-pv
spec:
  capacity:
    storage: 50Gi
  accessModes:
    - ReadWriteMany
  persistentVolumeReclaimPolicy: Retain
  nfs:
    server: incaapp3204
    path: /data/.starburst/logs
```

```yaml
# starburst-logs-pvc.yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: starburst-logs-pvc
spec:
  accessModes:
    - ReadWriteMany
  resources:
    requests:
      storage: 50Gi
```

Mount in SEP Helm values:
```yaml
additionalVolumes:
  - name: starburst-logs
    path: /data/starburst/var/log
    volume:
      persistentVolumeClaim:
        claimName: starburst-logs-pvc
```

### Fluent Bit DaemonSet

- Deploy as a **DaemonSet** in logging namespace.
- Configure `fluent-bit.conf`:
  - **INPUT**: tail `server.log` and `http-request.log`
  - **FILTER**: add metadata (service, environment)
  - **OUTPUT**: send to Splunk via HEC (port 8088, `Splunk_Send_Raw On`)
- Store Splunk HEC token in a **Kubernetes Secret**.

### Validation

Run test queries in SEP, then confirm in Splunk: `index=starburst_logs`

## Open Risks

- **Kerberos**: fix tracked in [ENG-1682](https://starburstdata.atlassian.net/browse/ENG-1682); expected in next LTS release (May, date TBC).
- **Regular status call**: Thierry attempted to reach INCA team today — call back scheduled for next week.
