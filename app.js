/**
 * AFOISOIMS – SOI Management Application
 * Handles CRUD operations for Statement of Intent (SOI) records.
 * Data is persisted in localStorage.
 */

const STORAGE_KEY = 'afoisoims_soi_records';

// ── DOM references ──────────────────────────────────────────────
const form          = document.getElementById('soi-form');
const formTitle     = document.getElementById('form-title');
const submitBtn     = document.getElementById('submit-btn');
const cancelBtn     = document.getElementById('cancel-btn');
const soiIdField    = document.getElementById('soi-id');
const nameField     = document.getElementById('applicant-name');
const refField      = document.getElementById('reference-number');
const typeField     = document.getElementById('intent-type');
const descField     = document.getElementById('description');
const dateField     = document.getElementById('date-submitted');
const statusField   = document.getElementById('status');
const searchInput   = document.getElementById('search-input');
const filterStatus  = document.getElementById('filter-status');
const tbody         = document.getElementById('soi-tbody');
const soiTable      = document.getElementById('soi-table');
const emptyMsg      = document.getElementById('empty-msg');
const modal         = document.getElementById('detail-modal');
const modalBackdrop = document.getElementById('modal-backdrop');
const modalClose    = document.getElementById('modal-close');
const modalBody     = document.getElementById('modal-body');

// ── Data layer ───────────────────────────────────────────────────
function loadRecords() {
  try {
    return JSON.parse(localStorage.getItem(STORAGE_KEY)) || [];
  } catch {
    return [];
  }
}

function saveRecords(records) {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(records));
}

function generateId() {
  return 'soi-' + Date.now() + '-' + Math.random().toString(36).slice(2, 7);
}

// ── Validation ───────────────────────────────────────────────────
function clearErrors() {
  document.querySelectorAll('.error-msg').forEach(el => el.textContent = '');
  document.querySelectorAll('.invalid').forEach(el => el.classList.remove('invalid'));
}

function setError(fieldEl, msgEl, message) {
  fieldEl.classList.add('invalid');
  msgEl.textContent = message;
}

function validateForm() {
  clearErrors();
  let valid = true;

  if (!nameField.value.trim()) {
    setError(nameField, document.getElementById('err-name'), 'Applicant name is required.');
    valid = false;
  }

  if (!refField.value.trim()) {
    setError(refField, document.getElementById('err-ref'), 'Reference number is required.');
    valid = false;
  }

  if (!typeField.value) {
    setError(typeField, document.getElementById('err-type'), 'Intent type is required.');
    valid = false;
  }

  if (!descField.value.trim()) {
    setError(descField, document.getElementById('err-desc'), 'Description is required.');
    valid = false;
  }

  if (!dateField.value) {
    setError(dateField, document.getElementById('err-date'), 'Date submitted is required.');
    valid = false;
  }

  return valid;
}

// ── Rendering ────────────────────────────────────────────────────
function statusBadge(status) {
  const map = {
    'Pending':      'badge-pending',
    'Under Review': 'badge-review',
    'Approved':     'badge-approved',
    'Rejected':     'badge-rejected',
    'Withdrawn':    'badge-withdrawn',
  };
  const cls = map[status] || 'badge-pending';
  return `<span class="badge ${cls}">${escapeHtml(status)}</span>`;
}

function escapeHtml(str) {
  const div = document.createElement('div');
  div.textContent = str;
  return div.innerHTML;
}

function renderList() {
  const records  = loadRecords();
  const query    = searchInput.value.trim().toLowerCase();
  const statFilt = filterStatus.value;

  const filtered = records.filter(r => {
    const matchSearch = !query ||
      r.applicantName.toLowerCase().includes(query) ||
      r.referenceNumber.toLowerCase().includes(query);
    const matchStatus = !statFilt || r.status === statFilt;
    return matchSearch && matchStatus;
  });

  tbody.innerHTML = '';

  if (filtered.length === 0) {
    soiTable.style.display = 'none';
    emptyMsg.style.display  = 'block';
    return;
  }

  soiTable.style.display = '';
  emptyMsg.style.display  = 'none';

  filtered.forEach(r => {
    const tr = document.createElement('tr');
    tr.innerHTML = `
      <td>${escapeHtml(r.referenceNumber)}</td>
      <td>${escapeHtml(r.applicantName)}</td>
      <td>${escapeHtml(r.intentType)}</td>
      <td>${escapeHtml(r.dateSubmitted)}</td>
      <td>${statusBadge(r.status)}</td>
      <td>
        <div class="action-btns">
          <button class="btn btn-view"   data-action="view"   data-id="${r.id}">View</button>
          <button class="btn btn-edit"   data-action="edit"   data-id="${r.id}">Edit</button>
          <button class="btn btn-danger" data-action="delete" data-id="${r.id}">Delete</button>
        </div>
      </td>
    `;
    tbody.appendChild(tr);
  });
}

// ── Form helpers ─────────────────────────────────────────────────
function resetForm() {
  form.reset();
  soiIdField.value = '';
  clearErrors();
  formTitle.textContent = 'Submit New SOI';
  submitBtn.textContent = 'Submit SOI';
  cancelBtn.style.display = 'none';
  // Default date to today
  dateField.value = new Date().toISOString().split('T')[0];
}

// ── CRUD actions ─────────────────────────────────────────────────
function createRecord(data) {
  const records = loadRecords();
  records.push({ id: generateId(), ...data });
  saveRecords(records);
}

function updateRecord(id, data) {
  const records = loadRecords().map(r => r.id === id ? { ...r, ...data } : r);
  saveRecords(records);
}

function deleteRecord(id) {
  saveRecords(loadRecords().filter(r => r.id !== id));
}

function getRecord(id) {
  return loadRecords().find(r => r.id === id) || null;
}

// ── Modal ────────────────────────────────────────────────────────
function openModal(record) {
  const fields = [
    ['Reference Number', record.referenceNumber],
    ['Applicant Name',   record.applicantName],
    ['Intent Type',      record.intentType],
    ['Date Submitted',   record.dateSubmitted],
    ['Status',           record.status],
    ['Description',      record.description],
  ];

  modalBody.innerHTML = fields
    .map(([label, value]) => `<dt>${escapeHtml(label)}</dt><dd>${escapeHtml(value)}</dd>`)
    .join('');

  modal.style.display        = 'flex';
  modalBackdrop.style.display = 'block';
  modalClose.focus();
}

function closeModal() {
  modal.style.display        = 'none';
  modalBackdrop.style.display = 'none';
}

// ── Event listeners ──────────────────────────────────────────────
form.addEventListener('submit', e => {
  e.preventDefault();
  if (!validateForm()) return;

  const data = {
    applicantName:   nameField.value.trim(),
    referenceNumber: refField.value.trim(),
    intentType:      typeField.value,
    description:     descField.value.trim(),
    dateSubmitted:   dateField.value,
    status:          statusField.value,
  };

  const editId = soiIdField.value;
  if (editId) {
    updateRecord(editId, data);
  } else {
    createRecord(data);
  }

  resetForm();
  renderList();
});

cancelBtn.addEventListener('click', () => {
  resetForm();
});

// Table action buttons (event delegation)
tbody.addEventListener('click', e => {
  const btn = e.target.closest('[data-action]');
  if (!btn) return;

  const { action, id } = btn.dataset;

  if (action === 'view') {
    const record = getRecord(id);
    if (record) openModal(record);

  } else if (action === 'edit') {
    const record = getRecord(id);
    if (!record) return;

    soiIdField.value    = record.id;
    nameField.value     = record.applicantName;
    refField.value      = record.referenceNumber;
    typeField.value     = record.intentType;
    descField.value     = record.description;
    dateField.value     = record.dateSubmitted;
    statusField.value   = record.status;

    formTitle.textContent = 'Edit SOI';
    submitBtn.textContent = 'Update SOI';
    cancelBtn.style.display = '';

    document.getElementById('soi-form-section').scrollIntoView({ behavior: 'smooth' });

  } else if (action === 'delete') {
    if (confirm('Are you sure you want to delete this SOI record?')) {
      deleteRecord(id);
      renderList();
    }
  }
});

// Search / filter
searchInput.addEventListener('input', renderList);
filterStatus.addEventListener('change', renderList);

// Modal close
modalClose.addEventListener('click', closeModal);
modalBackdrop.addEventListener('click', closeModal);
document.addEventListener('keydown', e => {
  if (e.key === 'Escape') closeModal();
});

// ── Init ─────────────────────────────────────────────────────────
resetForm();
renderList();
