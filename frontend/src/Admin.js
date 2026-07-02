import React, { useState } from "react";
import axios from "axios";

function Admin(){

const [name,setName] = useState("");
const [description,setDescription] = useState("");

const addCharacter = async () => {

  if(!name) return;

  await axios.post("http://127.0.0.1:8000/teach",{
    name:name,
    description:description
  });

  alert("Character added successfully");

  setName("");
  setDescription("");
};

return(

<div style={{textAlign:"center",marginTop:"50px"}}>

<h1>Admin Dashboard</h1>

<h3>Add New Character</h3>

<input
placeholder="Character name"
value={name}
onChange={(e)=>setName(e.target.value)}
/>

<br/><br/>

<input
placeholder="Description"
value={description}
onChange={(e)=>setDescription(e.target.value)}
/>

<br/><br/>

<button onClick={addCharacter}>
Add Character
</button>

</div>

);

}

export default Admin;