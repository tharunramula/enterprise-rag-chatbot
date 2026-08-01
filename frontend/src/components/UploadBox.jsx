import { useState } from "react";
import axios from "axios";

function UploadBox() {

  const [file, setFile] = useState(null);
  const [status, setStatus] = useState("");

  async function upload() {

    if (!file) {

      alert("Choose a PDF first.");

      return;

    }

    const formData = new FormData();

    formData.append("file", file);

    setStatus("Uploading...");

    try {

      const response = await axios.post(

        "http://127.0.0.1:8000/upload",

        formData,

        {
          headers: {
            "Content-Type": "multipart/form-data"
          }
        }

      );

      setStatus(response.data.message);

    }

    catch (err) {

      console.log(err);

      setStatus("Upload failed.");

    }

  }

  return (

    <div className="upload-box">

      <input

        type="file"

        accept=".pdf"

        onChange={(e) => setFile(e.target.files[0])}

      />

      <button onClick={upload}>

        Upload PDF

      </button>

      <p>{status}</p>

    </div>

  );

}

export default UploadBox;