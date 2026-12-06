import { useState } from 'react'

export default function Profile() {
    const [selfie, setSelfie] = useState(null)

    function handleChange(e) {
        const file = e.target.files[0]
        if (!file) return
        if (selfie) URL.revokeObjectURL(selfie)
        setSelfie(URL.createObjectURL(file))
    }

    return (
        <section className="flex flex-col items-center gap-6 p-6">
            <h1 className="text-3xl font-medium text-heading">Profile</h1>
            {selfie && (
                <img
                    src={selfie}
                    alt="Selfie"
                    className="size-48 rounded-full object-cover"
                />
            )}
            <label className="cursor-pointer rounded-lg bg-heading px-4 py-2 text-bg">
                Take a selfie
                <input
                    type="file"
                    accept="image/*"
                    capture="user"
                    onChange={handleChange}
                    className="hidden"
                />
            </label>
        </section>
    )
}
