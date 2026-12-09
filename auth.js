/**
 * KelasKita - Modul Autentikasi & Validasi Bersama
 * UPI Kampus di Cibiru
 *
 * Catatan Keamanan:
 * - Password tidak pernah disimpan dalam bentuk teks biasa.
 * - Verifikasi menggunakan salted SHA-256 digest.
 */
(function (global) {
  'use strict';

  const AUTH_SALT = 'kelaskita_upi_cibiru_2026_salt';
  const SESSION_KEY = 'kelaskita_auth_session';
  const USERS_KEY = 'kelaskita_users_v1';

  // Akun default tersimpan hanya dalam bentuk hash SHA-256 (tanpa plaintext)
  const DEFAULT_USERS = [
    {
      id: 'USR-ADMIN-01',
      username: 'admin',
      email: 'admin@kelaskita.upi.edu',
      name: 'Administrator KelasKita',
      role: 'admin',
      passwordHash: '4a28be0e9ca72fbf8dfa9d3e6e7db9e53913fec8da1c7c762274875e944ee799'
    }
  ];

  // Fallback pure-JS SHA-256 agar tetap berjalan di file:// maupun HTTP non-TLS
  function sha256Fallback(ascii) {
    function rightRotate(value, amount) {
      return (value >>> amount) | (value << (32 - amount));
    }

    const mathPow = Math.pow;
    const maxWord = mathPow(2, 32);
    const lengthProperty = 'length';
    let i, j;
    let result = '';

    const words = [];
    const asciiBitLength = ascii[lengthProperty] * 8;

    let hash = (sha256Fallback.h = sha256Fallback.h || []);
    const k = (sha256Fallback.k = sha256Fallback.k || []);
    let primeCounter = k[lengthProperty];

    const isComposite = {};
    for (let candidate = 2; primeCounter < 64; candidate++) {
      if (!isComposite[candidate]) {
        for (i = 0; i < 313; i += candidate) {
          isComposite[i] = candidate;
        }
        hash[primeCounter] = (mathPow(candidate, 0.5) * maxWord) | 0;
        k[primeCounter++] = (mathPow(candidate, 1 / 3) * maxWord) | 0;
      }
    }

    ascii += '\x80';
    while ((ascii[lengthProperty] % 64) - 56) ascii += '\x00';
    for (i = 0; i < ascii[lengthProperty]; i++) {
      j = ascii.charCodeAt(i);
      if (j >> 8) return '';
      words[i >> 2] |= j << (((3 - i) % 4) * 8);
    }
    words[words[lengthProperty]] = (asciiBitLength / maxWord) | 0;
    words[words[lengthProperty]] = asciiBitLength;

    const hashCopy = hash.slice(0);
    for (j = 0; j < words[lengthProperty]; ) {
      const w = words.slice(j, (j += 16));
      const oldHash = hashCopy.slice(0);

      for (i = 0; i < 64; i++) {
        const w15 = w[i - 15];
        const w2 = w[i - 2];

        const a = hashCopy[0];
        const e = hashCopy[4];
        const temp1 =
          hashCopy[7] +
          (rightRotate(e, 6) ^ rightRotate(e, 11) ^ rightRotate(e, 25)) +
          ((e & hashCopy[5]) ^ (~e & hashCopy[6])) +
          k[i] +
          (w[i] =
            i < 16
              ? w[i]
              : (w[i - 16] +
                  (rightRotate(w15, 7) ^ rightRotate(w15, 18) ^ (w15 >>> 3)) +
                  w[i - 7] +
                  (rightRotate(w2, 17) ^ rightRotate(w2, 19) ^ (w2 >>> 10))) |
                0);
        const temp2 =
          (rightRotate(a, 2) ^ rightRotate(a, 13) ^ rightRotate(a, 22)) +
          ((a & hashCopy[1]) ^ (a & hashCopy[2]) ^ (hashCopy[1] & hashCopy[2]));

        hashCopy.unshift((temp1 + temp2) | 0);
        hashCopy.pop();
        hashCopy[4] = (hashCopy[4] + temp1) | 0;
      }

      for (i = 0; i < 8; i++) {
        hashCopy[i] = (hashCopy[i] + oldHash[i]) | 0;
      }
    }

    for (i = 0; i < 8; i++) {
      for (j = 3; j + 1; j--) {
        const b = (hashCopy[i] >> (j * 8)) & 255;
        result += (b < 16 ? 0 : '') + b.toString(16);
      }
    }
    return result;
  }

  function utf8ToBinaryString(str) {
    if (typeof TextEncoder !== 'undefined') {
      const bytes = new TextEncoder().encode(str);
      let bin = '';
      for (let i = 0; i < bytes.length; i++) {
        bin += String.fromCharCode(bytes[i]);
      }
      return bin;
    }
    return unescape(encodeURIComponent(str));
  }

  async function hashPassword(password) {
    const payload = `${AUTH_SALT}:${password}`;
    if (typeof crypto !== 'undefined' && crypto.subtle && typeof TextEncoder !== 'undefined') {
      try {
        const data = new TextEncoder().encode(payload);
        const digest = await crypto.subtle.digest('SHA-256', data);
        return Array.from(new Uint8Array(digest))
          .map((b) => b.toString(16).padStart(2, '0'))
          .join('');
      } catch (e) {
        // fallback di bawah
      }
    }
    return sha256Fallback(utf8ToBinaryString(payload));
  }

  function getStoredUsers() {
    try {
      const raw = localStorage.getItem(USERS_KEY);
      if (raw) {
        const parsed = JSON.parse(raw);
        if (Array.isArray(parsed) && parsed.length > 0) {
          return parsed;
        }
      }
    } catch (e) {}
    localStorage.setItem(USERS_KEY, JSON.stringify(DEFAULT_USERS));
    return DEFAULT_USERS;
  }

  function getSession() {
    try {
      const raw = localStorage.getItem(SESSION_KEY);
      if (!raw) return null;
      const parsed = JSON.parse(raw);
      if (parsed && parsed.username && parsed.token) {
        return parsed;
      }
    } catch (e) {}
    return null;
  }

  function generateSessionToken() {
    if (typeof crypto !== 'undefined' && crypto.getRandomValues) {
      const arr = new Uint8Array(16);
      crypto.getRandomValues(arr);
      return Array.from(arr, (b) => b.toString(16).padStart(2, '0')).join('');
    }
    return `${Date.now().toString(36)}-${Math.random().toString(36).slice(2)}`;
  }

  async function login(identifier, password) {
    const cleanId = String(identifier || '').trim().toLowerCase();
    const rawPass = String(password || '');

    if (!cleanId || !rawPass) {
      return { ok: false, error: 'Username atau password salah' };
    }

    const users = getStoredUsers();
    const user = users.find(
      (u) =>
        String(u.username || '').toLowerCase() === cleanId ||
        String(u.email || '').toLowerCase() === cleanId
    );

    if (!user) {
      return { ok: false, error: 'Username atau password salah' };
    }

    const inputHash = await hashPassword(rawPass);
    if (inputHash !== user.passwordHash) {
      return { ok: false, error: 'Username atau password salah' };
    }

    const session = {
      id: user.id,
      username: user.username,
      email: user.email,
      name: user.name,
      role: user.role,
      token: generateSessionToken(),
      loginAt: new Date().toISOString()
    };

    localStorage.setItem(SESSION_KEY, JSON.stringify(session));
    return { ok: true, session };
  }

  function logout() {
    localStorage.removeItem(SESSION_KEY);
    window.location.replace('login.html');
  }

  function requireAuth() {
    const session = getSession();
    if (!session) {
      const currentPath = (window.location.pathname || '').split('/').pop() || 'index.html';
      const allowed = currentPath === 'operator.html' ? 'operator.html' : 'index.html';
      window.location.replace(`login.html?redirect=${encodeURIComponent(allowed)}`);
      return null;
    }
    return session;
  }

  function redirectIfAuthenticated(defaultTarget) {
    const session = getSession();
    if (session) {
      window.location.replace(defaultTarget || 'index.html');
      return true;
    }
    return false;
  }

  // =========================================================================
  // VALIDASI INPUT NOMOR BERSAMA
  // =========================================================================
  function showNumericError(inputEl, errorEl, message) {
    if (inputEl) {
      inputEl.classList.add('border-rose-500', 'bg-rose-50/40');
    }
    if (errorEl) {
      errorEl.textContent = message;
      errorEl.classList.remove('hidden');
    }
  }

  function clearNumericError(inputEl, errorEl) {
    if (inputEl) {
      inputEl.classList.remove('border-rose-500', 'bg-rose-50/40');
    }
    if (errorEl) {
      errorEl.textContent = '';
      errorEl.classList.add('hidden');
    }
  }

  function bindNumericField(inputEl, errorEl) {
    if (!inputEl || inputEl.dataset.numericBound === 'true') return;
    inputEl.dataset.numericBound = 'true';

    inputEl.addEventListener('input', function () {
      const raw = inputEl.value;
      if (/[^0-9]/.test(raw)) {
        inputEl.value = raw.replace(/[^0-9]/g, '');
        showNumericError(inputEl, errorEl, 'Hanya boleh diisi angka');
      } else {
        clearNumericError(inputEl, errorEl);
      }
    });

    inputEl.addEventListener('blur', function () {
      const val = inputEl.value.trim();
      if (val && /[^0-9]/.test(val)) {
        showNumericError(inputEl, errorEl, 'Hanya boleh diisi angka');
      }
    });
  }

  function validateNumericValue(inputEl, errorEl, opts) {
    const options = opts || {};
    const val = String(inputEl ? inputEl.value : '').trim();

    if (!val) {
      showNumericError(inputEl, errorEl, options.requiredMsg || 'Hanya boleh diisi angka');
      return false;
    }
    if (!/^[0-9]+$/.test(val)) {
      showNumericError(inputEl, errorEl, 'Hanya boleh diisi angka');
      return false;
    }
    if (options.minLen && val.length < options.minLen) {
      showNumericError(inputEl, errorEl, `Minimal ${options.minLen} digit angka`);
      return false;
    }
    const num = parseInt(val, 10);
    if (typeof options.minVal === 'number' && num < options.minVal) {
      showNumericError(inputEl, errorEl, `Nilai minimal adalah ${options.minVal}`);
      return false;
    }
    if (typeof options.maxVal === 'number' && num > options.maxVal) {
      showNumericError(inputEl, errorEl, `Nilai maksimal adalah ${options.maxVal}`);
      return false;
    }

    clearNumericError(inputEl, errorEl);
    return true;
  }

  global.KelasKitaAuth = {
    login,
    logout,
    getSession,
    requireAuth,
    redirectIfAuthenticated,
    hashPassword
  };

  global.KelasKitaValidation = {
    bindNumericField,
    validateNumericValue,
    showNumericError,
    clearNumericError
  };
})(window);
