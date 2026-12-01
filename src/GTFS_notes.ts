// load data from open api rapid bus GTFS transport api

import axios from "axios";
import type { AxiosRequestConfig } from "axios";
import fs from "fs";


downloadGTFSStatic()


async function downloadGTFSStatic(): Promise<void> {
    try  {
        // get stream response from api (use arraybuffer to load into nodejs)
        let config: AxiosRequestConfig = {
            url: "https://api.data.gov.my/gtfs-static/prasarana",
            params: {
                category: "rapid-bus-penang"
            },
            method: "GET",
            responseType: "stream"
        };

        // download the file into src directory
        const response = await axios.request(config);
        const fileStream = fs.createWriteStream("src/GTFS.zip");
        response.data.pipe(fileStream);

        fileStream.on("finish", () => {
            console.log("GTFS zip downloaded.");
        });
    } catch (error) {
        console.error('Error fetching data:', error);
    }
}