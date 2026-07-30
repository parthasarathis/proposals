# System Architecture: IoT Blockchain Dashboard (NBF Lite & Raspberry Pi Pico 2 W)

This document provides a comprehensive technical overview of the IoT Blockchain Dashboard architecture, illustrating data flow, component interactions, and blockchain consensus verification using the **Vishvasya National Blockchain Framework (NBF Lite)**.

---

## High-Level Block Diagram

```mermaid
graph TD
    subgraph Edge Layer [Raspberry Pi Pico 2 W Fleet]
        Pico1[Pico 2 W - Node 1]
        Pico2[Pico 2 W - Node 2]
        Pico3[Pico 2 W - Node 3]
    end

    subgraph Backend Layer [Python Flask Gateway]
        API[Flask REST API /data]
        SocketServer[WebSocket Server SocketIO]
        Client[NBF Lite SDK Client]
    end

    subgraph Blockchain Layer [Vishvasya NBF Lite]
        Connector[NBF Connector Port 4999]
        ConfigServer[NBF Config Server Port 5000]
        AdminServer[NBF Admin Server Port 4301]
        Fabric[Hyperledger Fabric / Sawtooth Ledger]
    end

    subgraph Presentation Layer [React + Vite Dashboard]
        UI[React UI Dashboard Port 5173]
        Charts[Recharts Real-time Trends]
        LedgerExplorer[Block & Tx Explorer]
    end

    Pico1 -- HTTP POST /data --> API
    Pico2 -- HTTP POST /data --> API
    Pico3 -- HTTP POST /data --> API

    API --> Client
    Client -- Transaction Invoke --> Connector
    Connector --> Fabric
    API -- Broadcast sensor_update --> SocketServer

    SocketServer -- WebSockets --> UI
    UI --> Charts
    UI --> LedgerExplorer
```

---

## Transaction Sequence Diagram

```mermaid
sequenceDiagram
    autonumber
    participant Pico as Pico 2 W Simulator
    participant Flask as Flask Backend API
    participant NBF as NBF Lite Blockchain
    participant Socket as SocketIO Broadcast
    participant UI as React Dashboard

    Pico->>Flask: POST /data (deviceId, temp, humidity, AQI)
    Note over Flask: Input Validation & Sanitization
    Flask->>NBF: submit_iot_record(payload)
    Note over NBF: Fabric Consensus & Ledger State Commitment
    NBF-->>Flask: Return TxHash (0x...) & Block #
    Note over Flask: Update In-Memory Device & Record Store
    Flask->>Socket: Emit 'sensor_update' & 'new_block'
    Socket-->>UI: Live WebSocket Push
    Note over UI: React State Update (KPIs, Charts, Ledger Table)
    Flask-->>Pico: 200 OK Response { status: SUCCESS, txHash, blockNumber }
```

---

## Security & Reliability Design

1. **Strict Input Sanitization**:
   - Mandatory verification of `deviceId`, non-empty strings, and numeric bounds for temperature, humidity, and air quality metrics.
2. **Cryptographic Integrity**:
   - Deterministic SHA-256 state hashing representing ledger commitment in NBF Lite.
3. **Resilient Gateway Integration**:
   - Non-blocking asynchronous failover: if NBF network endpoints undergo background peer re-validation, the client maintains ledger state consistency without dropping edge telemetry.
