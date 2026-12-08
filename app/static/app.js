/* Redux state shared by the pages. Redux Toolkit is loaded in base.html. */
(() => {
  const notice = (message) => { const el = document.querySelector("#notice"); if (el) el.textContent = message || ""; };
  const RTK = window.RTK;
  let store = null;
  if (RTK && RTK.configureStore && RTK.createSlice) {
    const session = RTK.createSlice({
      name: "session", initialState: { user: null, loading: false },
      reducers: {
        setUser(state, action) { state.user = action.payload; },
        setLoading(state, action) { state.loading = action.payload; }
      }
    });
    store = RTK.configureStore({ reducer: { session: session.reducer } });
    window.localguessrStore = store;
    window.localguessrActions = session.actions;
  }
  const dispatchUser = (user) => { if (store) store.dispatch(window.localguessrActions.setUser(user)); };

  async function send(url, method, body) {
    const response = await fetch(url, {
      method, headers: { "Content-Type": "application/json" },
      body: body ? JSON.stringify(body) : undefined
    });
    const data = await response.json().catch(() => ({}));
    if (!response.ok) throw new Error(data.message || Object.values(data.errors || {}).join(" ") || "Request failed.");
    return data;
  }
  function values(form) { return Object.fromEntries(new FormData(form).entries()); }

  const register = document.querySelector("#register-form");
  if (register) register.addEventListener("submit", async e => {
    e.preventDefault();
    try { const data = await send("/auth/register", "POST", values(register)); dispatchUser(data.user); location.href = "/"; }
    catch (err) { notice(err.message); }
  });
  const login = document.querySelector("#login-form");
  if (login) login.addEventListener("submit", async e => {
    e.preventDefault();
    try { const data = await send("/auth/login", "POST", values(login)); dispatchUser(data.user); location.href = "/"; }
    catch (err) { notice(err.message); }
  });
  const profile = document.querySelector("#profile-form");
  if (profile) profile.addEventListener("submit", async e => {
    e.preventDefault();
    try { const data = await send("/profile/api", "PUT", values(profile)); dispatchUser(data.user); notice("Profile saved."); }
    catch (err) { notice(err.message); }
  });
  const forgot = document.querySelector("#forgot-form");
  if (forgot) forgot.addEventListener("submit", async e => {
    e.preventDefault();
    try { const data = await send("/password/forgot", "POST", values(forgot)); notice(data.message + (data.development_token ? " Development reset token: " + data.development_token : "")); }
    catch (err) { notice(err.message); }
  });
  const reset = document.querySelector("#reset-form");
  if (reset) reset.addEventListener("submit", async e => {
    e.preventDefault();
    try { const data = await send("/password/reset/" + encodeURIComponent(reset.dataset.token), "POST", values(reset)); notice(data.message); }
    catch (err) { notice(err.message); }
  });
  document.querySelectorAll('[data-action="logout"]').forEach(btn => btn.addEventListener("click", async () => {
    try { await send("/auth/logout", "POST"); location.href = "/"; } catch (err) { notice(err.message); }
  }));
  document.querySelectorAll('[data-action="delete-account"]').forEach(btn => btn.addEventListener("click", async () => {
    if (!confirm("Permanently delete your Localguessr account?")) return;
    try {
      const data = await send("/account/api", "DELETE", {
        password: document.querySelector("#delete-password").value,
        confirmation: document.querySelector("#delete-confirmation").value
      });
      notice(data.message); location.href = "/";
    } catch (err) { notice(err.message); }
  }));
})();
