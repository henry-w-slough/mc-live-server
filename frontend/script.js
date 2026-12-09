const authButton = document.getElementById("authButton");
const authStatus = document.getElementById("authStatus");

authButton.addEventListener("click", async () => {

    authButton.disabled = true;
    authStatus.hidden = true;

    try {
        const response = await fetch("https://mc.slankserver.com/authentication", {
            credentials: "include",
            redirect: "manual"
        });

        if (response.type === "opaqueredirect" || response.status === 401 || response.status === 403) {
            authStatus.textContent = "Not authenticated.";
            authStatus.hidden = false;
            window.location.assign("https://mc.slankserver.com");
            return;
        }

        if (response.status !== 204) {
            throw new Error(`Unexpected authentication check status: ${response.status}`);
        }

        authStatus.textContent = "Authenticated with Cloudflare.";
        authStatus.hidden = false;
    }
    catch (error) {
        console.error("Could not verify Cloudflare Access authentication.", error);
        authStatus.textContent = "Could not verify authentication. Please try again.";
        authStatus.hidden = false;
    }
    finally {
        authButton.disabled = false;
    }
});