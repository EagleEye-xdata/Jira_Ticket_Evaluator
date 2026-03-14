document.addEventListener('DOMContentLoaded', () => {
    document.getElementById('eval-form').addEventListener('submit', async (e) => {
        e.preventDefault();
        
        const ticketId = document.getElementById('ticket-input').value;
        const prUrl = document.getElementById('pr-input').value;
        const btn = document.getElementById('run-btn');
        const statusBadge = document.getElementById('overall-status');
        
        btn.disabled = true;
        btn.textContent = "Validating Code Review...";
        statusBadge.textContent = "Processing...";
        statusBadge.className = 'status-badge';
        
        // Reset old data while loading
        document.getElementById('requirements-list').innerHTML = '';
        document.getElementById('executive-summary').textContent = 'Waiting for evaluation...';
        document.getElementById('recommendation-text').textContent = 'N/A';
        document.getElementById('confidence').textContent = 'Confidence: N/A';
        document.getElementById('ticket-id').textContent = 'Ticket: N/A';
        document.getElementById('pr-url').textContent = 'PR: N/A';

        try {
            const response = await fetch('/api/evaluate', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ ticket: ticketId, pr: prUrl })
            });

            if (!response.ok) {
                const errorData = await response.json();
                throw new Error(errorData.detail || 'Failed to evaluate');
            }

            const data = await response.json();
            renderDashboard(data);
        } catch (error) {
            statusBadge.textContent = 'Error: ' + error.message;
            statusBadge.style.backgroundColor = 'red';
        } finally {
            btn.disabled = false;
            btn.textContent = "Run AI Evaluation Tracker";
        }
    });
});

function renderDashboard(data) {
    // Header setup
    const statusBadge = document.getElementById('overall-status');
    statusBadge.textContent = data.overall_verdict;
    statusBadge.className = `status-badge ${data.overall_verdict.toLowerCase()}`;

    // Summary setup
    document.getElementById('executive-summary').textContent = data.executive_summary;
    document.getElementById('ticket-id').textContent = `Ticket: ${data.ticket_id}`;
    document.getElementById('pr-url').textContent = `PR: ${data.pr_url}`;
    document.getElementById('confidence').textContent = `Confidence: ${(data.overall_confidence * 100).toFixed(0)}%`;

    // Requirements list
    const reqList = document.getElementById('requirements-list');
    reqList.innerHTML = '';

    data.requirements.forEach(req => {
        const card = document.createElement('div');
        card.className = `requirement-card ${req.verdict.toLowerCase()}`;

        let evidenceHTML = '';
        if (req.evidence && req.evidence.length > 0) {
            evidenceHTML = `
                <div class="evidence-box">
                    <strong>Evidence (${req.evidence[0].source}):</strong>
                    <br>${req.evidence[0].file} (Lines: ${req.evidence[0].lines})
                    <pre>${req.evidence[0].snippet}</pre>
                </div>
            `;
        } else {
             evidenceHTML = `<div class="evidence-box"><em>No evidence found in code diff.</em></div>`;
        }

        let gapsHTML = '';
        if (req.gaps) {
            gapsHTML = `
                <div class="gaps-box">
                    <strong>Missing / Gaps:</strong> ${req.gaps}
                </div>
            `;
        }

        card.innerHTML = `
            <div class="req-header">
                <h3>${req.id} <span class="badge ${req.verdict.toLowerCase()}">${req.verdict}</span></h3>
                <small>Confidence: ${(req.confidence * 100).toFixed(0)}%</small>
            </div>
            <p>${req.description}</p>
            <p class="req-summary">${req.summary}</p>
            ${evidenceHTML}
            ${gapsHTML}
        `;
        
        reqList.appendChild(card);
    });

    // Recommendation
    document.getElementById('recommendation-text').textContent = data.recommendation;
}


