let ws, pc, localStream

async function guestLogin(){
  const payload = {
    name: document.getElementById("name").value,
    gender: document.getElementById("gender").value
  }

  const res = await fetch("/auth/guest", {
    method:"POST",
    headers:{ "Content-Type":"application/json" },
    body: JSON.stringify(payload)
  })

  const data = await res.json()
  localStorage.setItem("token", data.token)
  startApp()
}

function googleLogin(){
  alert("Google login coming soon 🚀")
}

function facebookLogin(){
  alert("Facebook login coming soon 🚀")
}

async function startApp(){
  if (!navigator.mediaDevices) {
    alert("Camera not supported here. Use HTTPS or localhost.")
    return
  }

  document.getElementById("login").style.display="none"
  document.getElementById("app").style.display="block"

  localStream = await navigator.mediaDevices.getUserMedia({
    video:true,
    audio:true
  })

  document.getElementById("local").srcObject = localStream

  ws = new WebSocket(`ws://${location.host}/ws`)

  ws.onmessage = async e=>{
    if(e.data==="CONNECTED"){
      document.getElementById("loader").style.display="none"
      initRTC()
      return
    }

    const msg = JSON.parse(e.data)

    if(msg.sdp){
      await pc.setRemoteDescription(msg)
      if(msg.type==="offer"){
        const ans = await pc.createAnswer()
        await pc.setLocalDescription(ans)
        ws.send(JSON.stringify(ans))
      }
    }

    if(msg.candidate){
      await pc.addIceCandidate(msg)
    }
  }
}

function initRTC(){
  pc = new RTCPeerConnection()

  localStream.getTracks().forEach(t =>
    pc.addTrack(t, localStream)
  )

  pc.ontrack = e=>{
    document.getElementById("remote").srcObject = e.streams[0]
  }

  pc.onicecandidate = e=>{
    if(e.candidate){
      ws.send(JSON.stringify(e.candidate))
    }
  }

  pc.createOffer().then(o=>{
    pc.setLocalDescription(o)
    ws.send(JSON.stringify(o))
  })
}

function sendMsg(){
  ws.send(document.getElementById("msg").value)
  document.getElementById("msg").value=""
}

function nextUser(){
  location.reload()
}
